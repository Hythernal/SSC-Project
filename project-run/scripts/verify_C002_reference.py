"""Independent numerical/traceability checks for C201-C203, without kinetic adoption."""
from pathlib import Path
import csv,json,hashlib,math,sys,subprocess
from datetime import datetime,timezone
import numpy as np
def read(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
run=Path(__file__).resolve().parents[1];out=run/'results/C002_reference';data=run/'01_input_data/approved/C002_v1'
manifest=json.loads((out/'run_manifest.json').read_text());summary=json.loads((out/'summary.json').read_text())
params={r['input_id']:float(r['SI_value']) for r in read(data/'parameters.csv')};assum={r['input_id']:json.loads(r['proposed_values']) for r in read(data/'assumptions.csv')}
obs={r['item_id']:r for r in read(data/'huot_observations.csv')};fits=read(out/'kinetic_fits.csv');residual=read(out/'kinetic_residuals.csv');scenarios=read(out/'thermo_scenarios.csv');pred=read(out/'predicted_PCT.csv');pct=read(out/'reference_PCT.csv');comparison=read(out/'PCT_comparison.csv')
gate=subprocess.run([sys.executable,'-B',str(run/'scripts/verify_C002.py'),'--require-approval'],capture_output=True,text=True,encoding='utf-8')
checks={'C002_approval_gate':gate.returncode==0,
 'approved_input_hashes_match':all(sha(run/n)==h for n,h in manifest['input_files'].items()),
 'code_and_result_hashes_match':sha(run/'scripts/analyze_C002_reference.py')==manifest['code_sha256'] and sha(run/manifest['reused_model_code']['path'])==manifest['reused_model_code']['sha256'] and all(sha(run/n)==h for n,h in manifest['output_files'].items()),
 '12_fits_use_only_unmilled_623K':len(fits)==12 and all(r['dataset_id']=='H99-U-DES-623' and len(r['calibration_input_ids'].split(';'))==8 and all(i.startswith('H99-U-DES-623-') for i in r['calibration_input_ids'].split(';')) for r in fits),
 'positive_rates_and_exponents':all(float(r['K_s_inverse'])>0 and (r['model']!='JMAK' or float(r['n'])>0) for r in fits),
 'fit_solver_success_and_refinement':all(r['solver_success']=='True' and float(r['refined_prediction_max_difference'])<1e-7 for r in fits),
 'raster_stresses_not_statistical_CI':len(read(out/'kinetic_raster_stress.csv'))==96 and all('not experimental confidence' in r['limit'] for r in read(out/'kinetic_raster_stress.csv')),
 '78_states_are_approved_one_factor_variations':len(scenarios)==78 and len({r['variation'] for r in scenarios})==13 and all(float(r['rho_H_m_inverse_squared']) in assum['C002-A01'] and float(r['reference_rho_H_m_inverse_squared']) in assum['C002-A02'] and float(r['rho_Mg_to_rho_H_ratio']) in assum['C002-A03'] and float(r['edge_fraction']) in assum['C002-A04'] and float(r['core_cutoff_over_b']) in assum['C002-A05'] for r in scenarios),
 'zero_density_energy_limit':all(float(r['MgH2_energy_J_per_m3'])==0 and float(r['Mg_energy_J_per_m3'])==0 for r in scenarios if float(r['rho_H_m_inverse_squared'])==0),
 'reference_state_gives_zero_correction':all(abs(float(r['delta_g_form_J_per_mol_H2']))<1e-9 and abs(float(r['pressure_ratio_to_reference'])-1)<1e-12 for r in scenarios if float(r['rho_H_m_inverse_squared'])==float(r['reference_rho_H_m_inverse_squared'])),
 'core_cutoff_domains_valid':all((not r['hydride_cutoff_ratio'] or float(r['hydride_cutoff_ratio'])>1) and (not r['metal_cutoff_ratio'] or float(r['metal_cutoff_ratio'])>1) for r in scenarios),
 'all_predicted_pressures_positive':all(float(r['predicted_absolute_pressure_Pa'])>0 for r in pred),
 'no_unapproved_fitted_parameter_adoption':not manifest['fitted_parameter_adoption'] and not summary['fitted_coefficients_reused_as_inputs'] and not (out/'predicted_kinetics.csv').exists(),
}
fit_errors=[];sse_errors=[]
for fit in fits:
    rows=[r for r in residual if r['fit_id']==fit['fit_id']];C=float(fit['capacity_proxy_source_wt_percent']);y0=float(fit['initial_release_offset_source_wt_percent']);K=float(fit['K_s_inverse'])
    sse=sum(float(r['residual_observed_minus_fitted_source_percentage_points'])**2 for r in rows)
    sse_errors.append(abs(sse-float(fit['SSE_source_wt_percentage_points_squared'])))
    for row in rows:
        t=float(row['time_s']);fitted=-float(row['fitted_signed_source_wt_percent']);a=(fitted-y0)/(C-y0)
        if fit['model']=='JMAK':expected=-math.expm1(-((K*t)**float(fit['n'])));fit_errors.append(abs(a-expected))
        elif fit['model']=='CV3':fit_errors.append(abs(a-(1-max(1-K*t,0)**3)))
        else:fit_errors.append(abs((1-2*a/3-(1-a)**(2/3))-min(K*t,1/3)))
checks['fit_predictions_satisfy_independent_model_equations']=max(fit_errors)<1e-12
checks['SSE_matches_original_scale_residuals']=max(sse_errors)<1e-10
# Independent hexagonal closed forms check the general matrix VRH calculation.
c11=params['C002-MG-C11'];c33=params['C002-MG-C33'];c12=params['C002-MG-C12'];c13=params['C002-MG-C13'];c44=params['C002-MG-C44'];c66=(c11-c12)/2
delta=(c11+c12)*c33-2*c13*c13;Bv=(2*(c11+c12)+4*c13+c33)/9;Br=delta/(c11+c12+2*c33-4*c13);Gv=((c11+c12+2*c33-4*c13)+12*c44+12*c66)/30;Gr=2.5*delta*c44*c66/(3*Bv*c44*c66+(c44+c66)*delta)
phase=read(out/'derived_phase_properties.csv');mg=phase[0];gh=(Gv+Gr)/2;bh=(Bv+Br)/2
checks['VRH_matches_independent_hexagonal_formula']=math.isclose(gh,float(mg['G_Pa']),rel_tol=1e-12) and math.isclose(bh,float(mg['B_Pa']),rel_tol=1e-12)
checks['elastic_bounds_and_positive_volumes']=Br>0 and Gr>0 and Bv>=Br and Gv>=Gr and all(float(p['molar_volume_m3_per_mol_reaction'])>0 and 0<float(p['nu'])<.5 for p in phase)
R=params['C002-NA']*params['C002-KB'];lookup={r['scenario_id']:r for r in scenarios};pressure_errors=[];gas_errors=[];energy_errors=[]
for row in pred:
    p0=float(row['reference_absolute_pressure_Pa']);p1=float(row['predicted_absolute_pressure_Pa']);dg=float(row['delta_g_form_J_per_mol_H2']);pressure_errors.append(abs(math.log(p1/p0)-dg/(R*623)))
for row in pct:gas_errors.append(abs(float(row['relative_gas_mu_J_per_mol_H2'])-R*623*math.log(float(row['absolute_pressure_Pa'])/100000)))
checks['pressure_shift_obeys_approved_free_energy_relation']=max(pressure_errors)<1e-12
checks['gas_chemical_potential_units_and_log_relation']=max(gas_errors)<1e-9 and len(pct)==88
ref=[r for r in obs.values() if r['dataset_id']=='H99-U-PCT-ABS'];low=min(float(r['H_content_value']) for r in ref);high=max(float(r['H_content_value']) for r in ref)
checks['comparison_withholds_milled_and_does_not_extrapolate']=all(r['target_input_id'].startswith('H99-M20-PCT-ABS-') and low<=float(r['source_content_wt_percent'])<=high for r in comparison) and len({r['target_input_id'] for r in comparison})==2
# A direction check is permitted; it does not convert this model into an affinity-dependent rate law.
affinities=[math.log(float(r['predicted_absolute_pressure_Pa'])/(p+float(r['pressure_offset_Pa']))) for r in pred for p in assum['C002-A22']['op_pressure_Pa_cases']]
checks['desorption_direction_on_modelled_PCT_domain']=min(affinities)>0
result=dict(status='PASS' if all(checks.values()) else 'FAIL',checked_utc=datetime.now(timezone.utc).isoformat(),checks=checks,maximum_model_identity_error=max(fit_errors),maximum_SSE_reconstruction_error=max(sse_errors),maximum_pressure_log_identity_error=max(pressure_errors),minimum_desorption_log_overdrive_on_modelled_domain=min(affinities),limitations='Numerical/traceability checks do not validate assumed defect densities, equilibrium proxy, capacity endpoints or kinetic mechanism. No kinetic density predictions have been generated before F001.')
(out/'verification.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps(dict(status=result['status'],checks=len(checks),errors=[k for k,v in checks.items() if not v],minimum_desorption_log_overdrive=min(affinities)),indent=2))
if not all(checks.values()):raise SystemExit(1)
