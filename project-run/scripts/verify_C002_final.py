"""Independent algebra, bounds and provenance checks for C204-C206."""
from pathlib import Path
import csv,json,hashlib,math,sys,subprocess
from datetime import datetime,timezone
import numpy as np
RUN=Path(__file__).resolve().parents[1];OUT=RUN/'results/C002_final'
def read(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def close(x,y):return math.isclose(float(x),float(y),rel_tol=2e-12,abs_tol=2e-12)
def calc(t,r):
    c=float(r['capacity_proxy_source_wt_percent']);y=float(r['initial_release_offset_source_wt_percent']);return y+(c-y)*(1-math.exp(-(float(r['K_predicted_s_inverse'])*t)**float(r['n_dimensionless'])))
checks={}
for s in ['verify_C002.py','verify_F001.py']:
    p=subprocess.run([sys.executable,'-B',str(RUN/'scripts'/s),'--require-approval'],capture_output=True,text=True,encoding='utf-8');checks[s+'_approval']=p.returncode==0
states=read(OUT/'kinetic_states.csv');byid={r['state_id']:r for r in states};points=read(OUT/'predictions_at_observations.csv');env=read(OUT/'validation_envelopes.csv');req=read(OUT/'required_rate_diagnostic.csv');summ=json.loads((OUT/'summary.json').read_text());manifest=json.loads((OUT/'run_manifest.json').read_text())
fits={r['input_id']:r for r in read(RUN/'01_input_data/approved/F001_v1/fitted_parameters.csv')};obs={r['item_id']:r for r in read(RUN/'01_input_data/approved/C002_v1/huot_observations.csv')};a={r['input_id']:json.loads(r['proposed_values']) for r in read(RUN/'01_input_data/approved/C002_v1/assumptions.csv')}
checks['manifest_inputs_outputs_and_code']=all(sha(RUN/n)==h for group in ['input_hashes','output_hashes'] for n,h in manifest[group].items()) and manifest['code_sha256']==sha(RUN/'scripts/analyze_C002_final.py')
checks['exact_grid_count_and_uniqueness']=len(states)==3240 and len(points)==19440 and len(byid)==3240 and len({(r['fitted_input_id'],r['reference_rho_H_m_inverse_squared'],r['rho_H_m_inverse_squared'],r['response_anchor_F']) for r in states})==3240
checks['all_states_on_approved_grid']=all(float(r['rho_H_m_inverse_squared']) in a['C002-A01'] and float(r['reference_rho_H_m_inverse_squared']) in a['C002-A02'] and float(r['response_anchor_F']) in a['C002-A16']+a['C002-A17'] for r in states)
checks['whole_fit_vectors_preserved']=all(all(close(r[k],fits[r['fitted_input_id']][fk]) for k,fk in [('K_reference_s_inverse','K_s_inverse'),('n_dimensionless','n_dimensionless'),('capacity_proxy_source_wt_percent','capacity_proxy_source_wt_percent'),('initial_release_offset_source_wt_percent','initial_release_offset_source_wt_percent')]) for r in states)
checks['independent_rate_law']=all(close(r['normalized_density_change'],(float(r['rho_H_m_inverse_squared'])-float(r['reference_rho_H_m_inverse_squared']))/(a['C002-A18']['rho_H_max_m^-2']-float(r['reference_rho_H_m_inverse_squared']))) and close(r['rate_multiplier'],float(r['response_anchor_F'])**float(r['normalized_density_change'])) and close(r['K_predicted_s_inverse'],float(r['K_reference_s_inverse'])*float(r['rate_multiplier'])) for r in states)
checks['rate_bounds_and_identity_controls']=all(.5<=float(r['rate_multiplier'])<=2 for r in states) and all(close(r['rate_multiplier'],1) for r in states if float(r['response_anchor_F'])==1 or r['rho_H_m_inverse_squared']==r['reference_rho_H_m_inverse_squared'])
checks['monotonic_and_inventory_bounds']=all(all(float(r['initial_release_offset_source_wt_percent'])-1e-12<=calc(t,r)<=float(r['capacity_proxy_source_wt_percent'])+1e-12 for t in [0,100,400,800,1950,1e6]) and all(calc(t,r)<=calc(u,r) for t,u in [(0,100),(100,400),(400,800),(800,1950)]) for r in states)
checks['independent_raw_predictions_and_residuals']=all(close(r['predicted_signed_source_wt_percent'],-calc(float(r['source_time_s']),byid[r['state_id']])) and close(r['residual_observed_minus_predicted_percentage_points'],float(r['observed_signed_source_wt_percent'])-float(r['predicted_signed_source_wt_percent'])) and close(r['observed_signed_source_wt_percent'],obs[r['target_input_id']]['H_content_value']) for r in points)
checks['source_and_mapped_extrapolation_flags']=all(close(r['mapped_reference_time_s'],float(r['source_time_s'])*float(byid[r['state_id']]['rate_multiplier'])) and (r['outside_source_calibration_time']=='True')==(not 400<=float(r['source_time_s'])<=1950) and (r['outside_mapped_reference_calibration_time']=='True')==(not 400<=float(r['mapped_reference_time_s'])<=1950) and (r['extrapolation']=='True')==(r['outside_source_calibration_time']=='True' or r['outside_mapped_reference_calibration_time']=='True') for r in points)
pointgroups={}
for r in points:pointgroups.setdefault(r['state_id'],[]).append(r)
checks['RMSE_independently_recomputed']=all(close(r['RMSE_milled_source_percentage_points'],math.sqrt(sum(float(p['residual_observed_minus_predicted_percentage_points'])**2 for p in pointgroups[r['state_id']])/6)) for r in states)
checks['conditional_characteristic_times']=len(read(OUT/'characteristic_times.csv'))==3240 and all(all(close((calc(float(r['t_alpha'+label+'_s']),byid[r['state_id']])-float(byid[r['state_id']]['initial_release_offset_source_wt_percent']))/(float(byid[r['state_id']]['capacity_proxy_source_wt_percent'])-float(byid[r['state_id']]['initial_release_offset_source_wt_percent'])),q) for label,q in [('50',.5),('90',.9)]) for r in read(OUT/'characteristic_times.csv'))
ok=True
for r in env:
    tt=float(r['source_time_s']);ob=obs[r['target_input_id']];dt=float(ob['digitization_bound_x']);selected=[s for s in states if r['response_family'] in s['response_family'].split(';') and s['reference_rho_H_m_inverse_squared']==r['reference_rho_H_m_inverse_squared']]
    lo=min(calc(max(0,tt-dt),s) for s in selected);hi=max(calc(tt+dt,s) for s in selected)
    ok &= close(lo,r['predicted_release_min']) and close(hi,r['predicted_release_max']) and len(selected)==int(r['input_vector_count']) and (r['intersects_observed_raster_envelope']=='True')==(hi>=float(r['observed_raster_low']) and lo<=float(r['observed_raster_high']))
checks['independent_joint_validation_envelopes']=bool(ok)
checks['inverse_diagnostic_round_trip']=all(close(float(fits[r['fitted_input_id']]['initial_release_offset_source_wt_percent'])+(float(fits[r['fitted_input_id']]['capacity_proxy_source_wt_percent'])-float(fits[r['fitted_input_id']]['initial_release_offset_source_wt_percent']))*(1-math.exp(-(float(fits[r['fitted_input_id']]['K_s_inverse'])*float(r['required_apparent_multiplier'])*float(r['time_s']))**float(fits[r['fitted_input_id']]['n_dimensionless']))),-float(obs[r['target_input_id']]['H_content_value'])) for r in req)
checks['no_milled_refit_or_new_physical_inputs']=not manifest['fit_to_ball_milled'] and manifest['new_physical_inputs']==0 and not summ['fit_to_ball_milled'] and summ['new_inputs_or_assumptions_after_F001']==0 and all('not a new adopted' in r['interpretation'] for r in req)
checks['reported_zero_coverage_supported']=all(not any(r['intersects_observed_raster_envelope']=='True' for r in env if r['response_family']==f) and summ['response_family_comparison'][f]['covered_points_at_main_reference']==0 for f in ['small','wide'])
refmanifest=json.loads((RUN/'results/C002_reference/run_manifest.json').read_text())
checks['original_thermodynamic_results_preserved']=all(sha(RUN/n)==h for n,h in refmanifest['output_files'].items())
checks['mobility_branch_leaves_equilibrium_unchanged']=not any('response_anchor_F' in r for r in read(RUN/'results/C002_reference/thermo_scenarios.csv')) and all(sha(RUN/n)==h for n,h in refmanifest['output_files'].items() if any(s in n for s in ['thermo','PCT']))
checks['hypotheses_and_output_deferrals_explicit']=len(read(OUT/'hypotheses.csv'))==6 and [r['output_id'] for r in read(OUT/'output_status.csv')]==[f'O{i}' for i in range(1,11)] and next(r['status'] for r in read(OUT/'output_status.csv') if r['output_id']=='O4')=='Deferred' and all(next(r['status'] for r in read(OUT/'output_status.csv') if r['output_id']==i)=='Excluded' for i in ['O6','O7'])
result=dict(status='PASS' if all(checks.values()) else 'FAIL',checked_utc=datetime.now(timezone.utc).isoformat(),checks=checks,failed=[k for k,v in checks.items() if not v],limits='Algebra, approval provenance, lumped bounds and evaluated scenarios only. No experimental validation of assumed density/rate law; no spatial conservation or analytical PDE agreement claimed.')
(OUT/'verification.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({'status':result['status'],'checks':len(checks),'failed':result['failed']}));sys.exit(0 if all(checks.values()) else 1)
