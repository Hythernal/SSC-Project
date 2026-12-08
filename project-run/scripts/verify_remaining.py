"""Verify C03/C04 provenance, geometry, graph-space interpolation and retained source ambiguity."""
from pathlib import Path
from decimal import Decimal,localcontext
import argparse,csv,json,hashlib,math
def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
p=argparse.ArgumentParser();p.add_argument('--run-root',type=Path,default=Path(__file__).resolve().parent.parent);p.add_argument('--output-root',type=Path);a=p.parse_args();run=a.run_root;root=a.output_root or run
d=run/'01_input_data';g=json.loads((d/'consolidated_review.json').read_text());m=json.loads((root/'results/stage05/run_manifest.json').read_text());checks={}
checks['explicit_approved_scope']=g['status']=='approved' and {'C03','C04','C05'}<=set(g['proposed_calculations'])
checks['approved_baseline_unchanged']=sha(d/'approved/baseline_C001_v1.json')==m['approved_baseline_sha256']
checks['all_dependencies_approved']=all(g['included_item_hashes'].get(i)==v for i,v in m['input_record_hashes'].items())
checks['all_output_hashes']=all(sha(root/name)==v for name,v in m['output_hashes'].items())
checks['no_new_D_or_fit_coefficient_adoption']=m['no_intrinsic_diffusivity_calculated'] and m['no_fitted_coefficients_adopted_as_physical_inputs'] and m['no_new_material_input_introduced']
params={r['item_id']:r for r in read(d/'approved/parameters.csv')};obs={r['item_id']:r for r in read(d/'approved/observations.csv')}
dd=read(root/'results/stage04/dislocation_descriptors.csv');checks['eight_distinct_phase_specific_states']=len(dd)==8 and len({r['specimen_id'] for r in dd})==8
spacing=True
with localcontext() as ctx:
    ctx.prec=40
    for r in dd:
        rho=Decimal(params[r['input_id']]['value_or_range']);expected=Decimal(1)/rho.sqrt()
        spacing &= abs(float(expected)-float(r['spacing_m']))<float(expected)*1e-13
        spacing &= math.isclose(float(r['spacing_m'])*1e9,float(r['spacing_nm']),rel_tol=1e-13)
        spacing &= r['phase']==('MgH2 as milled' if r['state']=='AM' else 'Mg after dehydrogenation')
checks['independent_Decimal_spacing_and_SI_units']=spacing
shared=read(root/'results/stage05/pct_shared_content.csv');summ=read(root/'results/stage05/pct_branch_summary.csv');checks['PCT_counts']=len(shared)==29 and sum(int(r['sample_count']) for r in summ)==44
interp=True;max_interp_error=0.
for r in shared:
    x=float(r['source_content_wt_percent'])
    for kind,prefix in [('unmilled','H99-U'),('milled','H99-M20')]:
        rr=[obs[i] for i in r[kind+'_input_IDs'].split(';')]
        interp &= all(q['dataset_id']==prefix+'-PCT-'+r['branch'] for q in rr)
        if len(rr)==1:expected=float(rr[0]['reported_pressure_Pa']);interp &= x==float(rr[0]['H_content_value'])
        else:
            aa,bb=rr;xa,xb=float(aa['H_content_value']),float(bb['H_content_value']);interp &= xa<=x<=xb and xa!=xb
            expected=math.exp(math.log(float(aa['reported_pressure_Pa']))+(x-xa)/(xb-xa)*math.log(float(bb['reported_pressure_Pa'])/float(aa['reported_pressure_Pa'])))
        error=abs(expected-float(r[kind+'_reported_pressure_Pa']))/expected;max_interp_error=max(max_interp_error,error);interp &= error<1e-12
    interp &= math.isclose(float(r['milled_reported_pressure_Pa'])-float(r['unmilled_reported_pressure_Pa']),float(r['milled_minus_unmilled_reported_pressure_Pa']),abs_tol=1e-8)
checks['independent_log_interpolation_no_extrapolation']=interp
checks['original_pressure_axis_units']=all(math.isclose(float(r['y_raw'])*1e5,float(r['reported_pressure_Pa']),rel_tol=2e-7) and not r['pH2_Pa'] for r in obs.values() if '-PCT-' in r['dataset_id'])
duplicate=[r for r in obs.values() if r['dataset_id']=='H99-M20-PCT-DES' and r['H_content_value']=='0.18861925']
checks['vertical_points_retained_not_averaged']=len(duplicate)==3 and next(int(r['duplicate_content_extra_points']) for r in summ if r['dataset_id']=='H99-M20-PCT-DES')==2 and all(float(r['source_content_wt_percent'])>float(duplicate[0]['H_content_value']) for r in shared if r['branch']=='DES')
comparisons=read(root/'results/stage04/composition_comparison.csv');highest_rho=max(comparisons,key=lambda r:float(r['as_milled_rho_m_inverse_squared']))
checks['density_capacity_counterexample_preserved']=highest_rho['composition']=='FeTiH/rGO' and max(comparisons,key=lambda r:float(r['absorbed_at_100_s_source_wt_percent']))['composition']=='FeTiH/GO' and max(comparisons,key=lambda r:float(r['desorbed_at_200_s_source_wt_percent']))['composition']=='FeTiH/GO'
h=read(root/'results/stage05/hypotheses.csv');checks['hypotheses_use_required_categories']=len(h)==6 and {r['classification'] for r in h}<=set(['consistent','inconsistent','not distinguishable'])
checks['no_thermodynamic_fit_or_response_regression']=not any(k in shared[0] for k in ['enthalpy','entropy','diffusivity','equilibrium_pressure'])
result=dict(status='PASS' if all(checks.values()) else 'FAIL',checks=checks,errors=[k for k,v in checks.items() if not v],max_log_interpolation_relative_error=max_interp_error,
    interpretation='Numerical and provenance checks only; geometric spacing is not a measured transport distance, and observed PCT is not an equilibrium thermodynamic fit')
(root/'results/stage05/verification.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps(result,indent=2));raise SystemExit(0 if all(checks.values()) else 1)
