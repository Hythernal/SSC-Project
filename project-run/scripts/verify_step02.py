"""Check supplied-data transcription, units and separation from approved inputs."""
from pathlib import Path
import csv, json, hashlib, math, re
from datetime import datetime
from zoneinfo import ZoneInfo

RUN=Path(__file__).resolve().parent.parent
DATA=RUN/'01_input_data'
def rows(path):
    with path.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))

rec=json.loads((DATA/'extraction/digitization_records.json').read_text(encoding='utf-8'))
errors=[]
counts={}
all_points=[]
all_parameters=[]
for i in range(2,10):
    batch=f'B{i:03}'
    data=rows(DATA/f'proposed/{batch}_v1.csv')
    counts[batch]=len(data)
    if any(row['approval_status']!='pending' for row in data):errors.append(batch+': new input prematurely approved')
    for row in data:
        (all_points if row['status']=='digitized' else all_parameters).append(row)
for cid,c in rec['calibrations'].items():
    image=DATA/'proposed/evidence'/c['image']
    if hashlib.sha256(image.read_bytes()).hexdigest()!=c['image_sha256']:
        errors.append(cid+': evidence image fingerprint mismatch')
    if not (DATA/'proposed/evidence'/f'{cid}-overlay.svg').is_file():errors.append(cid+': no review overlay')
    slope,intercept=c['y_coeff']
    for pixel,value in c['y_anchors']:
        got=slope*pixel+intercept
        expected=math.log10(value) if c['y_type']=='log10' else value
        if abs(got-expected)>c['max_y_anchor_residual']+1e-10:errors.append(cid+': calibration anchor mismatch')

expected_counts={r['dataset_id']:r['digitized_samples'] for r in rec['datasets']}
actual_counts={key:0 for key in expected_counts}
for row in all_points:
    actual_counts[row['dataset_id']]+=1
    cid=next(r['figure'] for r in rec['datasets'] if r['dataset_id']==row['dataset_id'])
    c=rec['calibrations'][cid]
    x=float(row['pixel_x']);y=float(row['pixel_y'])
    (px0,x0),(px1,x1)=c['x_anchors']
    restored=x0+(x-px0)*(x1-x0)/(px1-px0)
    # Pixel locations are stored to 0.001 px; account for that serialization precision.
    serialization_tolerance=.0006*abs((x1-x0)/(px1-px0))+1e-6
    if not math.isclose(restored,float(row['x_raw']),rel_tol=2e-6,abs_tol=serialization_tolerance):errors.append(row['item_id']+': raw-x calibration mismatch')
    mapped_y=c['y_coeff'][0]*y+c['y_coeff'][1]
    if c['y_type']=='log10':mapped_y=10**mapped_y
    if cid=='S11-F2' and 'Plot-clipped' in row['notes']:mapped_y=min(1,max(0,mapped_y))
    if not math.isclose(mapped_y,float(row['y_raw']),rel_tol=2e-6,abs_tol=2e-6):errors.append(row['item_id']+': raw-y calibration mismatch')
    if row['pH2_Pa'] or row['fH2_Pa_if_used']:errors.append(row['item_id']+': unresolved pressure promoted to absolute/fugacity')
    if row['sample_kind']!='digitized_curve_trace_sample_not_original_laboratory_record':errors.append('Missing graphical-sample qualification')
    lower=float(row['digitization_bound_y_low']);upper=float(row['digitization_bound_y_high'])
    if cid=='H99-F5':
        value=float(row['reported_pressure_Pa'])
        if not math.isclose(value,float(row['y_raw'])*100000,rel_tol=2e-7):errors.append('Incorrect 0.1 MPa conversion')
        if c['y_type']!='log10':errors.append('PCT logarithmic calibration missing')
    else:
        value=float(row['reacted_fraction'] or row['H_content_value'])
        factor=60 if cid=='S11-F2' else 1
        if not math.isclose(float(row['time_s']),float(row['x_raw'])*factor,rel_tol=2e-7):errors.append('Time conversion mismatch')
        if cid=='S11-F2':
            if 450<=x<650 and 180<=y<390:errors.append('Legend pixel misidentified as curve data')
            if not 0<=value<=1:errors.append('Reacted fraction outside plotted bounds')
    if not lower-1e-5<=value<=upper+1e-5:errors.append('Point outside its digitization envelope')
if actual_counts!=expected_counts:errors.append('Dataset row count mismatch')
if len(all_points)!=223 or len(all_parameters)!=36:errors.append('Unexpected extraction record totals')

parameters={r['item_id']:r for r in all_parameters}
for item,expected in {'H99-XRD-GAMMA-STRAIN':'1.18(4)','H99-XRD-BETA-STRAIN':'1.12(2)','H99-XRD-GAMMA-SIZE':'17.1(7)','H99-XRD-BETA-SIZE':'11.9(1)','H99-XRD-MGO-SIZE':'6.7(3)'}.items():
    if parameters[item]['raw_value_or_range']!=expected:errors.append('Original Table 1 notation not preserved: '+item)
if not math.isclose(sum(float(parameters[f'H99-XRD-{phase}-W']['value_or_range']) for phase in ['GAMMA','BETA','MGO']),1):errors.append('Table 1 phase-fraction transcription does not sum to one')
if any('THREE standard deviations' not in r['uncertainty'] for r in all_parameters if r['batch_id']=='B003'):errors.append('Table 1 uncertainty convention lost')

approved=rows(DATA/'approved/parameters.csv')
approved_points=rows(DATA/'approved/observations.csv')
if {r['item_id'] for r in approved}!={'P-H99-PCT-T','P-H99-MILL-T'} or approved_points:errors.append('Existing approval scope expanded')

for rel in ['01_input_data/step02_review.md','01_input_data/proposed/B002_v1.md']:
    path=RUN/rel
    for dest in re.findall(r'\]\(([^)]+)\)',path.read_text(encoding='utf-8')):
        if '://' in dest:continue
        if not (path.parent/dest.split('#')[0]).exists():errors.append('Broken local review link: '+dest)

report=dict(checked_on_local=datetime.now(ZoneInfo('Europe/Warsaw')).isoformat(timespec='seconds'),
            status='PASS' if not errors else 'FAIL',pending_batch_counts=counts,
            source_curves=len(expected_counts),digitized_samples=len(all_points),
            new_reported_parameters=len(all_parameters),approved_parameters=len(approved),approved_observations=len(approved_points),
            original_measurement_uncertainties='Unavailable where explicitly stated; no invented error bars',
            checks=['Image fingerprints','Axis-anchor residuals','Pixel/raw coordinate agreement','Log-pressure unit conversion','Minute/second conversion','Explicit legend exclusion','Extraction bounds','Source uncertainty notation','Source-state separation and approval boundary','Review links'],
            material_fits_or_simulations_run=False,errors=errors)
(RUN/'results/step02_digitization_checks.json').write_text(json.dumps(report,indent=2)+'\n',encoding='utf-8')
print(json.dumps(report,indent=2))
raise SystemExit(1 if errors else 0)
