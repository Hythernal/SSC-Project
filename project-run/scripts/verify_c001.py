"""Verify input documentation, raster calibration and XLSX data; no material calculation."""
from pathlib import Path
import csv,json,hashlib,zipfile,xml.etree.ElementTree as ET
from collections import Counter
ROOT=Path(__file__).resolve().parent.parent
DATA=ROOT/'01_input_data'; REVIEW=DATA/'C001'
def rows(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
errors=[];checks={}
gate=json.loads((DATA/'consolidated_review.json').read_text())
manifest=rows(REVIEW/'included_inputs.csv')
checks['included_IDs_exact']=set(r['item_id'] for r in manifest)==set(gate['included_item_ids'])
checks['no_duplicate_manifest_IDs']=len(manifest)==len(set(r['item_id'] for r in manifest))
checks['submission_snapshot_statuses_preserved']=all(r['approval_status']==('approved' if r['batch_id']=='B001' else 'pending') for r in manifest)
approved_records=rows(DATA/'approved/parameters.csv')+rows(DATA/'approved/observations.csv')
checks['approved_record_scope']=(len(approved_records)==len(manifest) and {r['item_id'] for r in approved_records}==set(gate['included_item_ids'])) if gate.get('status')=='approved' else len(approved_records)==2
checks['proposed_assumptions_preserved']=all(r['approval_status']=='pending' and not r['decision_reference'] for r in rows(DATA/'assumptions.csv'))
trace=json.loads((REVIEW/'P26_digitization.json').read_text())
observations=rows(DATA/'proposed/B011_v1.csv')
checks['trace_sample_count']=len(observations)==len(trace['samples'])==98
checks['six_trace_series']=len(set(r['dataset_id'] for r in observations))==6
for r,s in zip(observations,trace['samples']):
    p=trace['calibration'][s['branch']]
    x=(float(r['pixel_x'])-p['x0'])*p['t1']/(p['x1']-p['x0'])
    y=(float(r['pixel_y'])-p['y0'])*p['v1']/(p['y1']-p['y0'])
    if abs(x-float(r['time_s']))>1e-4 or abs(y-float(r['H_content_value']))>1e-6:errors.append('Raster calibration mismatch '+r['item_id'])
    if not(float(r['digitization_bound_y_low'])<=y<=float(r['digitization_bound_y_high'])):errors.append('Digitization envelope mismatch '+r['item_id'])
    if r['pH2_Pa'] or r['fH2_Pa_if_used']:errors.append('Unverified pressure convention adopted '+r['item_id'])
    if s['branch']=='DES' and y>=0:errors.append('Release sign lost '+r['item_id'])
checks['raw_raster_calibration_and_signs']=not errors
NS={'s':'http://schemas.openxmlformats.org/spreadsheetml/2006/main'}
with zipfile.ZipFile(REVIEW/'C001_v1_review.xlsx') as z:
    shared=[]
    if 'xl/sharedStrings.xml' in z.namelist():
        shared=[''.join(e.itertext()) for e in ET.fromstring(z.read('xl/sharedStrings.xml')).findall('s:si',NS)]
    def matrix(index):
        out=[];root=ET.fromstring(z.read(f'xl/worksheets/sheet{index}.xml'))
        for rr in root.findall('s:sheetData/s:row',NS):
            record=[]
            for c in rr.findall('s:c',NS):
                if c.find('s:f',NS) is not None:errors.append('Unexpected material/formula cell in review workbook')
                v=c.find('s:v',NS)
                text='' if v is None else v.text
                if c.get('t')=='s':text=shared[int(text)]
                elif c.get('t')=='inlineStr':text=''.join(c.find('s:is',NS).itertext())
                record.append((c.get('r'),text))
            out.append(record)
        return out
    def col(address):return ''.join(c for c in address if c.isalpha())
    def numcol(n):
        t=''
        while n:n,k=divmod(n-1,26);t=chr(65+k)+t
        return t
    original={r['item_id']:r for p in (DATA/'proposed').glob('*.csv') for r in rows(p)}
    workbook_ids=[]
    for index in [2,3]:
        mat=matrix(index);headers={col(a):v for a,v in mat[0]}
        for row in mat[1:]:
            rec={headers[col(a)]:v for a,v in row if col(a) in headers}
            item=rec.get('item_id')
            if not item:continue
            workbook_ids.append(item);raw=original[item]
            for key,value in raw.items():
                if key=='approval_status':
                    expected='approved' if raw['batch_id']=='B001' else 'pending'
                    if rec.get(key)!=expected:errors.append('XLSX approval status mismatch '+item)
                    continue
                actual=rec.get(key,'')
                if actual==value:continue
                try:
                    if abs(float(actual)-float(value))<=max(1e-10,abs(float(value))*1e-12):continue
                except (ValueError,TypeError):pass
                errors.append(f'XLSX source mismatch {item} {key}')
            if index==3:
                if abs(float(rec['SI_source_basis_fraction'])-float(raw['H_content_value'])/100)>1e-10:errors.append('XLSX SI unit conversion mismatch '+item)
    checks['XLSX_exact_selected_IDs']=set(workbook_ids)==set(gate['included_item_ids']) and len(workbook_ids)==len(manifest)
    checks['XLSX_source_fields_and_SI_conversions']=not any('XLSX' in e for e in errors)
    checks['five_workbook_sheets']=len(ET.fromstring(z.read('xl/workbook.xml')).findall('s:sheets/s:sheet',NS))==5
    checks['review_no_formulas']=not any('formula' in e for e in errors)
errors.extend(k for k,v in checks.items() if not v)
result=dict(status='PASS' if not errors else 'FAIL',checks=checks,errors=errors,included_records=len(manifest),
            selected_batch_counts=dict(Counter(r['batch_id'] for r in manifest)),material_calculations_run=False,
            scientific_calculations_authorized=bool(not errors and gate.get('status')=='approved'),approval_status=gate.get('approval_status'))
(ROOT/('results/C001_approval_checks.json' if gate.get('status')=='approved' else 'results/C001_documentation_checks.json')).write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
print(json.dumps(result,indent=2));raise SystemExit(1 if errors else 0)
