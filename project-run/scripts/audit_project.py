"""Final traceability audit for the approved reduced calculation run."""
from pathlib import Path
import argparse,csv,json,hashlib,subprocess,sys,re,os
from pypdf import PdfReader
from decimal import Decimal,localcontext
from datetime import datetime
from zoneinfo import ZoneInfo

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
p=argparse.ArgumentParser();p.add_argument('--run-root',type=Path,default=Path(__file__).resolve().parent.parent);a=p.parse_args();run=a.run_root;data=run/'01_input_data';final=run/'final'
c=subprocess.run([sys.executable,str(run/'scripts/validate_inputs.py'),'--self-check','--require-calculation-approval'],capture_output=True,text=True,encoding='utf-8');validation=json.loads(c.stdout);checks={'approval_validator':c.returncode==0}
gate=json.loads((data/'consolidated_review.json').read_text());baseline=json.loads((data/'approved/baseline_C001_v1.json').read_text())
checks['exact_C001_approved_set']=len(gate['included_item_ids'])==231 and gate['proposed_calculations']==['C01','C02','C03','C04','C05'] and gate['decision_text']=='Approve C001 v1 with the documented limits and deferrals'
checks['original_approved_baseline_preserved']=sha(data/'approved/baseline_C001_v1.json')==gate['approved_baseline_sha256'] and all(sha(data/n)==h for n,h in baseline['approved_files'].items())
checks['no_new_approved_inputs']=len(read(data/'approved/parameters.csv'))==46 and len(read(data/'approved/observations.csv'))==185 and len(read(data/'approved/assumptions.csv'))==5
stage3=json.loads((run/'results/stage03/run_manifest.json').read_text());stage5=json.loads((run/'results/stage05/run_manifest.json').read_text())
checks['stage3_output_and_code_hashes']=all(sha(run/'figures/stage03'/Path(n).name if n.startswith('figures/') else run/'results/stage03'/n)==h for n,h in stage3['output_files'].items()) and sha(run/'scripts/stage03_kinetics.py')==stage3['code_sha256']
checks['remaining_output_and_code_hashes']=all(sha(run/n)==h for n,h in stage5['output_hashes'].items()) and sha(run/'scripts/remaining_analysis.py')==stage5['code_sha256']
checks['prior_numerical_verification_passes']=all(json.loads((run/n).read_text())['status']=='PASS' for n in ['results/stage03/verification.json','results/stage05/verification.json'])
checks['input_dependencies_match_approval']=all(gate['included_item_hashes'].get(i)==h for m in [stage3,stage5] for i,h in m['input_record_hashes'].items())
checks['no_fit_to_physical_input_adoption']=not stage3['fitted_parameters_reused_as_physical_inputs'] and stage5['no_fitted_coefficients_adopted_as_physical_inputs']
checks['no_unapproved_transport_prediction']=stage5['no_intrinsic_diffusivity_calculated'] and stage5['no_new_material_input_introduced']
rr=read(run/'results/stage04/dislocation_descriptors.csv');checks['independent_spacing_identity']=all(abs(float(r['rho_m_inverse_squared'])*float(r['spacing_m'])**2-1)<1e-12 for r in rr)
h=read(run/'results/stage05/hypotheses.csv');checks['six_explicit_hypotheses']=len(h)==6 and {r['classification'] for r in h}=={'consistent','inconsistent','not distinguishable'}
status=read(final/'output_status.csv');checks['O1_through_O10_accounted_for']=[r['output_id'] for r in status]==[f'O{i}' for i in range(1,11)] and next(r['status'] for r in status if r['output_id']=='O4')=='Deferred' and all(next(r['status'] for r in status if r['output_id']==o)=='Excluded' for o in ['O6','O7'])
pdf=final/'final_report.pdf';pages=PdfReader(pdf).pages;text='\n'.join(page.extract_text() for page in pages)
checks['report_has_expected_pages_and_core_content']=len(pages)==11 and all(s in text for s in ['8.61','44.72','7.23','2.70','H01','H06','Not distinguishable','unmilled','623','thermodynamic'])
review=json.loads((final/'render_review.json').read_text());checks['all_final_report_pages_visually_reviewed']=review['pdf_sha256']==sha(pdf) and review['reviewed_pages']==list(range(1,len(pages)+1)) and review['status']=='PASS'
checks['source_library_hashes']=all(sha(run.parent/r['local_relative_path'])==r['sha256'] for r in read(data/'sources.csv'))
checks['execution_policy_recorded']=all(s in (run/'run_policy.md').read_text() for s in ['Always continue','Approval is still required','C001'])
checks['report_sources_not_turned_into_new_numerical_benchmark']='qualitative' in (final/'final_report.md').read_text() and 'No additional milling duration' in (final/'updated_plan.md').read_text()
broken=[]
for path in [final/'final_report.md',run/'README.md',run/'execution_checklist.md',run/'results/stage04/README.md',run/'results/stage05/README.md']:
    for dest in re.findall(r'\]\(([^)]+)\)',path.read_text()):
        if '://' in dest:continue
        dest=dest.strip('<>').split('#')[0]
        target=(path.parent/dest).resolve()
        if not target.is_file() and target not in [(final/'final_audit.json').resolve(),(final/'package_manifest.json').resolve()]:broken.append(str(path)+': '+dest)
checks['final_navigation_links_exist']=not broken
result=dict(status='PASS' if all(checks.values()) else 'FAIL',checked_on_local=datetime.now(ZoneInfo('Europe/Warsaw')).isoformat(timespec='seconds'),checks=checks,errors=[k for k,v in checks.items() if not v],broken_links=broken,
    completed_calculations=['C01','C02','C03','C04','C05'],completed_scope='C001 v1 reduced calculation and assessment package',
    deferred_or_excluded=['Quantitative D(T) and defect-response law','Trapping','Spatial diffusion/moving-front solver','Equilibrium thermodynamic and hysteresis fitting','Original four-defect nine-state matrix'],
    fitted_parameters_remain_results=True,new_scientific_inputs=0,new_approval_requests_required_for_this_run=0,report_pages=len(pages),
    original_source_measurement_uncertainty='Unavailable where documented; not replaced by raster or numerical uncertainty',
    numerical_verification_limits='No conservation/analytical-diffusion or equilibrium-response-control verification claimed for unimplemented models')
(final/'final_audit.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
if not all(checks.values()):print(json.dumps(result,indent=2));raise SystemExit(1)
files=[]
for directory,dirs,names in os.walk(run,followlinks=False):
    dirs[:]=[x for x in dirs if x not in ['__pycache__','.git','.codex','.agents'] and not (Path(directory)/x).stat().st_file_attributes&1024]
    for name in names:
        path=Path(directory)/name
        if path==final/'package_manifest.json':continue
        files.append(dict(relative_path=path.relative_to(run).as_posix(),size=path.stat().st_size,sha256=sha(path)))
sources=[dict(source_id=r['source_id'],relative_to_project_root=r['local_relative_path'],sha256=r['sha256']) for r in read(data/'sources.csv')]
manifest=dict(package='Mg-MgH2 C001 v1 completed reduced run',base='Paths under files are relative to project-run; source paths are relative to its parent project folder',approval_baseline_sha256=sha(data/'approved/baseline_C001_v1.json'),files=sorted(files,key=lambda r:r['relative_path']),source_files=sources,manifest_self_excluded=True,
    required_reproduction_environment='Python and results/stage03/requirements.txt plus final/requirements-report.txt; preserve supplied source folder tree',
    reproduction=['python scripts/validate_inputs.py --self-check --require-calculation-approval','python scripts/stage03_kinetics.py','python -B scripts/verify_stage03.py','python scripts/remaining_analysis.py','python -B scripts/verify_remaining.py','python scripts/build_final_report.py','Render and inspect final PDF; renew render_review.json for the resulting PDF hash','python -B scripts/audit_project.py'])
(final/'package_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8');print(json.dumps(dict(status=result['status'],checks=len(checks),package_files=len(files),source_fingerprints=len(sources),report_pages=len(pages),new_scientific_inputs=0),indent=2))
