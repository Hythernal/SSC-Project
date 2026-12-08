"""Independent equation, provenance, bounds and result checks for Stage 3."""
from pathlib import Path
import argparse,importlib.util,csv,json,hashlib,math
import numpy as np
from scipy.optimize import brentq

def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
parser=argparse.ArgumentParser();parser.add_argument('--run-root',type=Path,default=Path(__file__).resolve().parent.parent)
parser.add_argument('--results-dir',type=Path);parser.add_argument('--fit-script',type=Path);parser.add_argument('--figures-dir',type=Path);args=parser.parse_args()
run=args.run_root;out=args.results_dir or run/'results/stage03';script=args.fit_script or run/'scripts/stage03_kinetics.py'
spec=importlib.util.spec_from_file_location('stage03_math',script);module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
manifest=json.loads((out/'run_manifest.json').read_text());checks={};issues=[]
figures=args.figures_dir or run/'figures/stage03'
checks['output_artifact_hashes']=all(sha(figures/Path(name).name if name.startswith('figures/') else out/name)==digest for name,digest in manifest['output_files'].items())
gate=json.loads((run/'01_input_data/consolidated_review.json').read_text())
approved=run/'01_input_data/approved'
checks['explicit_C001_approval']=gate['status']=='approved' and manifest['approval_id']=='C001 v1'
checks['approved_baseline_unchanged']=sha(approved/'baseline_C001_v1.json')==manifest['approved_baseline_sha256']
checks['canonical_input_files_unchanged']=all(sha(approved/name)==h for name,h in manifest['approved_input_files'].items())
checks['only_approved_dependencies_used']=set(manifest['input_ids'])<=set(gate['included_item_ids']) and all(gate['included_item_hashes'][i]==h for i,h in manifest['input_record_hashes'].items())
checks['stage_scope_only_C01_C02']=manifest['calculation_ids']==['C01','C02'] and not manifest['fitted_parameters_reused_as_physical_inputs']
fits=read(out/'kinetic_fits.csv');points=read(out/'fit_residuals.csv');metrics=read(out/'p26_metrics.csv');fixed=read(out/'huot_fixed_time.csv');stress=read(out/'raster_sensitivity.csv')
checks['expected_result_coverage']=len(fits)==18 and len(points)==294 and len(metrics)==6 and len(fixed)==5 and len(stress)==144

# Mathematical fixtures validate numerical code, not new material inputs or conditions.
alpha=np.linspace(.001,.999,121)
cv_t=1-np.cbrt(1-alpha)
cvd_t=1-2*alpha/3-(1-alpha)**(2/3)
checks['CV3_equation_inverse']=np.max(abs(module.conversion('CV3',cv_t,[0])-alpha))<1e-12
checks['CVD3_equation_inverse']=np.max(abs(module.conversion('CVD3',cvd_t,[0])-alpha))<1e-10
independent=[]
for u in [.0001,.01,.1,.2,.32]:
    root=brentq(lambda x:1-2*x/3-(1-x)**(2/3)-u,0,1,xtol=1e-14)
    independent.append(abs(root-module.conversion('CVD3',[u],[0])[0]))
checks['CVD3_independent_root_agreement']=max(independent)<1e-10
synthetic_t=np.linspace(.02,3.,70)
exact=1-np.exp(-(synthetic_t**1.5));recovered=module.fit_curve('JMAK',synthetic_t,exact,1.)
checks['noiseless_JMAK_parameter_recovery']=abs(recovered['k']-1)<1e-7 and abs(recovered['n']-1.5)<1e-7
checks['positive_parameters_and_solver_success']=all(float(r['rate_s_inverse'])>0 and (not r['n'] or float(r['n'])>0) and r['solver_success']=='True' for r in fits)
checks['solver_refinement_agreement']=max(float(r['refined_prediction_max_difference_wt_percentage_points']) for r in fits)<1e-6
checks['JMAK_multistart_agreement']=max(float(r['multistart_SSE_spread']) for r in fits)<1e-9
checks['all_raster_stress_fits_converged']=all(r['success']=='True' for r in stress)
bounds=True;sse=True;equation=True
for r in fits:
    pp=[p for p in points if p['dataset_id']==r['dataset_id'] and p['model']==r['model']]
    residual=np.array([float(p['residual_signed_wt_percentage_points']) for p in pp])
    sse &= abs(float(residual@residual)-float(r['SSE_wt_percentage_points_squared']))<1e-10
    k=float(r['rate_s_inverse']);t=np.array([float(p['time_s']) for p in pp]);x=np.array([float(p['prediction_conversion']) for p in pp])
    bounds &= bool(np.all((x>=0)&(x<=1)))
    tt=np.linspace(0,float(r['last_fit_time_s']),1001)
    theta=np.log([k,float(r['n'])]) if r['model']=='JMAK' else [np.log(k)]
    xx=module.conversion(r['model'],tt,theta)
    bounds &= bool(np.all(xx>=0) and np.all(xx<=1) and np.all(np.diff(xx)>=-1e-12) and xx[0]==0)
    if r['model']=='JMAK':expected=1-np.exp(-(k*t)**float(r['n']));equation &= np.max(abs(expected-x))<1e-12
    elif r['model']=='CV3':
        incomplete=x<1-1e-10;equation &= np.max(abs((1-np.cbrt(1-x[incomplete]))-k*t[incomplete]))<1e-10
    else:
        incomplete=x<1-1e-10;equation &= np.max(abs(1-2*x[incomplete]/3-(1-x[incomplete])**(2/3)-k*t[incomplete]))<1e-10
checks['fractions_bounded_monotone_and_zero_origin']=bounds
checks['nominal_predictions_satisfy_declared_equations']=bool(equation)
checks['residual_SSE_reconstruction']=bool(sse)
by_id={r['item_id']:r for r in read(approved/'observations.csv')}
interpolation=True
for r in metrics:
    for name,f in [('t50',.5),('t90',.9)]:
        ids=r[name+'_input_IDs'].split(';');a,b=(by_id[x] for x in ids)
        ya,yb=abs(float(a['H_content_value'])),abs(float(b['H_content_value']));threshold=f*float(r['source_maximum_wt_percent'])
        ta,tb=float(a['time_s']),float(b['time_s']);value=float(r[name+'_s'])
        interpolation &= ya<=threshold<=yb and ta<=value<=tb
        interpolation &= abs(ta+(threshold-ya)*(tb-ta)/(yb-ya)-value)<1e-8
        interpolation &= r[name+'_all_stresses_bracketed']=='True'
for r in fixed:
    for state in ['U','M20']:
        a,b=(by_id[i] for i in r[state+'_bracketing_input_IDs'].split(';'))
        ta,tb=float(a['time_s']),float(b['time_s']);target=float(r['time_s'])
        value=float(a['H_content_value'])+(float(b['H_content_value'])-float(a['H_content_value']))*(target-ta)/(tb-ta)
        interpolation &= ta<=target<=tb and abs(value-float(r[state+'_value_wt_percent']))<1e-10
        interpolation &= abs(value/100-float(r[state+'_SI_source_basis_fraction']))<1e-12
checks['thresholds_fixed_times_and_SI_conversions']=bool(interpolation)
checks['no_observed_points_clipped_at_conversion_one']=any(float(p['magnitude_conversion'])>1 for p in points)
checks['fitting_script_matches_manifest']=sha(script)==manifest['code_sha256']
checks={name:bool(ok) for name,ok in checks.items()}
for name,ok in checks.items():
    if not ok:issues.append(name)
result=dict(stage=3,status='PASS' if not issues else 'FAIL',checks=checks,errors=issues,
            max_CVD3_independent_root_error=float(max(independent)),max_solver_refinement_difference_wt_percentage_points=max(float(r['refined_prediction_max_difference_wt_percentage_points']) for r in fits),
            interpretation='Numerical/provenance checks; global model adequacy remains limited by systematic residuals and missing measurement uncertainty')
(out/'verification.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps(result,indent=2));raise SystemExit(1 if issues else 0)
