"""Documentation/integrity gate for C002; does not run a material model."""
from pathlib import Path
import argparse,csv,json,hashlib,math,sys
from datetime import datetime,timezone
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def main(run,require):
    folder=run/'01_input_data/C002';request=json.loads((folder/'approval_request.json').read_text(encoding='utf-8'))
    manifest=json.loads((folder/'C002_v1_manifest.json').read_text(encoding='utf-8'))
    params=read(folder/'parameters.csv');assum=read(folder/'assumptions.csv');obs=read(folder/'huot_observations.csv');context=read(folder/'external_density_context.csv');sources=read(folder/'sources.csv')
    canonical={r['item_id']:r for r in read(run/'01_input_data/approved/observations.csv')}
    canonical_params={r['item_id']:r for r in read(run/'01_input_data/approved/parameters.csv')}
    ids=[r['input_id'] for r in params+assum]
    checks={
      '38_unique_proposed_records':len(ids)==38 and len(set(ids))==38,
      'proposed_records_pending':all(r['approval_status']=='pending' for r in params+assum),
      'six_evidence_categories_respected':all(r['evidence_category'] in ['measured','digitized','literature parameter','fitted','assumed sensitivity input','not available'] for r in params+assum),
      'complete_parameter_provenance':all(all(str(r[k]).strip() for k in ['raw_value','raw_unit','SI_value','SI_unit','source_id','source_location','phase_specimen','extraction_method','uncertainty','intended_use','compatibility_limits']) for r in params),
      '87_huot_records_preserve_approved_fields':len(obs)==87 and all(all(r[k]==v for k,v in canonical[r['item_id']].items()) for r in obs),
      'reused_scope_not_implicitly_approved':all(r['renewed_applicability_status']=='pending C002' for r in obs+context),
      'eight_external_density_records_preserved':len(context)==8 and all(all(r[k]==v for k,v in canonical_params[r['item_id']].items()) for r in context),
      'original_B001_context_preserved':len(read(folder/'retained_b001_context.csv'))==2 and all(all(r[k]==v for k,v in canonical_params[r['item_id']].items()) for r in read(folder/'retained_b001_context.csv')),
      'source_files_match_hashes':all(not r['local_file'] or sha(folder/r['local_file'])==r['sha256'] for r in sources),
      'frozen_package_hashes':all(sha(folder/r['relative_path'])==r['sha256'] for r in manifest['files']),
      'C001_baseline_unchanged':sha(run/'01_input_data/approved/baseline_C001_v1.json')==request['canonical_C001_baseline_sha256'],
      'exact_request_IDs_match_tables':set(request['new_parameter_ids']+request['assumption_ids'])==set(ids) and set(request['reused_observation_ids'])=={r['item_id'] for r in obs} and set(request['reused_context_ids'])=={r['item_id'] for r in context},
      'request_remains_pending_no_calculation':request['status']=='pending' and not request['numerical_inputs_authorized'] and request['new_material_calculations_run']==0,
      'fitted_result_gate_explicit':'F001' in request['downstream_fitted_parameter_approval'],
    }
    conversions=[]
    for r in params:
        raw=float(r['raw_value']);value=float(r['SI_value']);factor={'GPa':1e9,'angstrom':1e-10,'%':.01}.get(r['raw_unit'],1)
        conversions.append(math.isclose(raw*factor,value,rel_tol=1e-14,abs_tol=0))
    checks['parameter_SI_conversions']=all(conversions)
    aa={r['input_id']:r for r in assum}
    checks['capacity_and_offset_SI_conversions']=all(all(math.isclose(a/100,b,rel_tol=1e-14,abs_tol=1e-16) for a,b in zip(json.loads(aa[k]['proposed_values']),json.loads(aa[k]['SI_values']))) for k in ['C002-A19','C002-A21'])
    decision_path=folder/'approval_decision.json';approved=run/'01_input_data/approved/C002_v1'
    decision=json.loads(decision_path.read_text()) if decision_path.exists() else {}
    base=json.loads((approved/'baseline.json').read_text()) if (approved/'baseline.json').exists() else {}
    expected=set(request['new_parameter_ids']+request['assumption_ids']+request['reused_observation_ids']+request['reused_context_ids'])
    def authorized(d,b):
        return d.get('batch_id')=='C002' and d.get('version')==1 and d.get('status')=='approved' and d.get('decision_text')=='Approve C002 v1 with the documented limits' and set(d.get('approved_item_ids',[]))==expected and d.get('calculation_ids')==request['calculation_ids'] and d.get('proposal_manifest_sha256')==sha(folder/'C002_v1_manifest.json') and d.get('proposal_request_sha256')==sha(folder/'approval_request.json') and b.get('decision_sha256')==sha(decision_path) and b.get('status')=='approved' and all(sha(approved/n)==h for n,h in b.get('approved_files',{}).items()) and len(b.get('approved_files',{}))==5
    allowed=bool(decision and base and authorized(decision,base))
    log=read(run/'01_input_data/approval_log.csv');logged=[r for r in log if r['batch_id']=='C002' and r['batch_version']=='1']
    checks['explicit_C002_approval_and_log']=allowed and len(logged)==1 and logged[0]['approval_status']=='approved' and logged[0]['decision_text']==decision['decision_text'] and set(logged[0]['item_ids'].split(';'))==expected
    checks['reject_pending_changed_version_or_scope']=allowed and all(not authorized({**decision,**mutation},base) for mutation in [{'status':'pending'},{'version':2},{'approved_item_ids':[]},{'proposal_manifest_sha256':'changed'}])
    approved_param=read(approved/'parameters.csv');approved_assum=read(approved/'assumptions.csv')
    checks['approved_values_equal_frozen_proposal']=all(all(r[k]==v for k,v in orig.items() if k!='approval_status') and r['approval_status']=='approved' and r['C002_decision_reference'] for orig,r in zip(params+assum,approved_param+approved_assum)) and len(approved_param)==len(params) and len(approved_assum)==len(assum)
    adopted=run/'01_input_data/F001/approval_decision.json'
    adoption_allowed=False
    if adopted.exists():
        from verify_F001 import check_f001
        adoption_allowed=check_f001(run)['fitted_parameter_adoption_allowed']
    result=dict(status='C002_APPROVED_VERIFIED' if all(checks.values()) else 'FAIL',checked_utc=datetime.now(timezone.utc).isoformat(),checks=checks,scientific_calculation_allowed=allowed and all(checks.values()),fitted_parameter_adoption_allowed=adoption_allowed,explanation='C002 inputs approved; frozen proposal status retained. F001 decision and baseline independently control fitted-result adoption.',parameters=len(params),assumptions=len(assum),huot_observations=len(obs),external_density_context=len(context),retained_B001_context=2,proposed_material_calculations_run=0)
    (folder/'documentation_checks.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps({k:result[k] for k in ['status','scientific_calculation_allowed','parameters','assumptions','huot_observations','proposed_material_calculations_run']}))
    if not all(checks.values()):print(json.dumps(checks,indent=2));raise SystemExit(1)
    if require and not result['scientific_calculation_allowed']:print('C002 scientific approval is missing or invalid');raise SystemExit(2)
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--run',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--require-approval',action='store_true');a=p.parse_args();main(a.run,a.require_approval)
