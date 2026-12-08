"""Exact F001 fitted-parameter adoption gate; no fitting or model execution."""
from pathlib import Path
import csv,json,hashlib,sys,argparse
from datetime import datetime,timezone
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def check_f001(run):
    f=run/'01_input_data/F001';a=run/'01_input_data/approved/F001_v1';c=run/'01_input_data/approved/C002_v1'
    req=json.loads((f/'approval_request.json').read_text());dec=json.loads((f/'approval_decision.json').read_text());base=json.loads((a/'baseline.json').read_text());rows=read(a/'fitted_parameters.csv');proposed=read(f/'fitted_parameters.csv')
    expected=set(req['proposed_input_ids'])
    def authorized(d):return d.get('status')=='approved' and d.get('batch_id')=='F001' and d.get('version')==1 and d.get('decision_text')=='Approve F001 v1 with the documented limits' and set(d.get('approved_input_ids',[]))==expected and d.get('proposal_request_sha256')==sha(f/'approval_request.json')
    log=[r for r in read(run/'01_input_data/approval_log.csv') if r['batch_id']=='F001' and r['batch_version']=='1']
    cb=json.loads((c/'baseline.json').read_text())
    checks={
      'explicit_exact_versioned_approval':authorized(dec),
      'reject_pending_wrong_version_or_scope':all(not authorized({**dec,**x}) for x in [{'status':'pending'},{'version':2},{'approved_input_ids':[]},{'proposal_request_sha256':'changed'}]),
      'frozen_F001_review_and_results':all(sha(f/n)==h for n,h in req['files'].items()) and all(sha(run/'results/C002_reference'/n)==h for n,h in req['source_results'].items()),
      '36_unique_joint_vectors':len(rows)==36 and {r['input_id'] for r in rows}==expected and len(expected)==36,
      'four_nominal_plus_32_paired_raster':sum(r['stress_case']=='nominal' for r in rows)==4 and all(sum(r['reference_fit_id']==key for r in rows)==9 for key in req['nominal_fit_ids']),
      'approved_values_preserve_paired_results':all(all(r[k]==v for k,v in p.items() if k!='approval_status') and r['approval_status']=='approved' for p,r in zip(proposed,rows)),
      'approved_baseline_matches_decision_and_csv':base['decision_sha256']==sha(f/'approval_decision.json') and base['approved_files']=={'fitted_parameters.csv':sha(a/'fitted_parameters.csv')} and base['proposal_request_sha256']==sha(f/'approval_request.json'),
      'C002_baseline_unchanged_and_approved':sha(c/'baseline.json')==req['C002_approved_baseline_sha256'] and cb['status']=='approved' and all(sha(c/n)==h for n,h in cb['approved_files'].items()),
      'decision_log_matches':len(log)==1 and log[0]['approval_status']=='approved' and log[0]['decision_text']==dec['decision_text'] and set(log[0]['item_ids'].split(';'))==expected,
      'only_JMAK_and_positive_parameters':all(r['reference_fit_id'].startswith('F001-JMAK-') and float(r['K_s_inverse'])>0 and float(r['n_dimensionless'])>0 and 0<=float(r['initial_release_offset_source_wt_percent'])<float(r['capacity_proxy_source_wt_percent']) for r in rows),
      'extrapolation_and_scope_explicit':dec['conditional_extrapolation_approved'] and '400-1950' in req['scope'] and req['calculations']==['C204','C205 kinetic comparison'],
    }
    return dict(status='F001_APPROVED_VERIFIED' if all(checks.values()) else 'FAIL',fitted_parameter_adoption_allowed=all(checks.values()),checks=checks,joint_vectors=36,decision_text=dec['decision_text'])
if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--run',type=Path,default=Path(__file__).resolve().parents[1]);p.add_argument('--require-approval',action='store_true');args=p.parse_args();r=check_f001(args.run);r['checked_utc']=datetime.now(timezone.utc).isoformat();(args.run/'01_input_data/F001/documentation_checks.json').write_text(json.dumps(r,indent=2)+'\n',encoding='utf-8');print(json.dumps(dict(status=r['status'],checks=len(r['checks']),joint_vectors=36,adoption_allowed=r['fitted_parameter_adoption_allowed'])));sys.exit(0 if r['fitted_parameter_adoption_allowed'] else 1)
