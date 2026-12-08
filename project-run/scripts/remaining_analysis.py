"""Finish C001 C03/C04 using approved records; no fitted coefficient enters a physical model."""
from pathlib import Path
import argparse,csv,json,hashlib,subprocess,sys,platform,importlib.metadata
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write(p,rows):
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def rh(r):return hashlib.sha256(json.dumps({k:v for k,v in r.items() if k!='approval_status'},ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()

def bracket(rs,x):
    xx=np.array([float(r['H_content_value']) for r in rs]);j=int(np.searchsorted(xx,x))
    if j<len(xx) and xx[j]==x:
        if np.count_nonzero(xx==x)>1:raise ValueError('Shared source content has multiple pressures; a single value is not defined')
        return rs[j],rs[j],float(rs[j]['reported_pressure_Pa'])
    if j==0 or j==len(xx):raise ValueError('PCT extrapolation is not permitted')
    a,b=rs[j-1],rs[j];w=(x-xx[j-1])/(xx[j]-xx[j-1])
    p=10**((1-w)*np.log10(float(a['reported_pressure_Pa']))+w*np.log10(float(b['reported_pressure_Pa'])))
    return a,b,float(p)

def main(run,output):
    c=subprocess.run([sys.executable,str(run/'scripts/validate_inputs.py'),'--require-calculation-approval'],capture_output=True,text=True,encoding='utf-8')
    if c.returncode:raise RuntimeError(c.stdout+c.stderr)
    data=run/'01_input_data';gate=json.loads((data/'consolidated_review.json').read_text());assert {'C03','C04','C05'}<=set(gate['proposed_calculations'])
    ps={r['item_id']:r for r in read(data/'approved/parameters.csv')};obs=read(data/'approved/observations.csv');used=set()
    for path in ['results/stage04','results/stage05','figures/stage04','figures/stage05']:(output/path).mkdir(parents=True,exist_ok=True)
    d4=output/'results/stage04';d5=output/'results/stage05'
    labels={'U':'Pure milled reference','F':'FeTiH','R':'FeTiH/rGO','G':'FeTiH/GO'}
    descriptors=[]
    for code in ['U','F','R','G']:
        for state,phase in [('AM','MgH2 as milled'),('DH','Mg after dehydrogenation')]:
            item=f'P26-{code}-{state}-RHO';r=ps[item];rho=float(r['value_or_range']);ell=rho**-.5;used.add(item)
            descriptors.append(dict(input_id=item,specimen_id=r['specimen_id'],composition=labels[code],state=state,phase=phase,
                rho_m_inverse_squared=rho,spacing_m=ell,spacing_nm=ell*1e9,formula='ell=rho^(-1/2)',rho_evidence=r['status'],input_approval='approved C001 v1',
                uncertainty='Unavailable: source rho uncertainty not reported',interpretation='Dimensional geometric descriptor; no hydrogen path length, connectivity, trap parameter or diffusivity inferred',
                source_id=r['source_id'],source_location=r['source_location']))
    write(d4/'dislocation_descriptors.csv',descriptors)
    comparisons=[]
    for code in ['F','R','G']:
        desc=next(r for r in descriptors if r['input_id']==f'P26-{code}-AM-RHO');a=ps[f'P26-{code}-ABS-100S'];d=ps[f'P26-{code}-DES-200S'];used.update([a['item_id'],d['item_id']])
        comparisons.append(dict(composition=labels[code],as_milled_rho_m_inverse_squared=desc['rho_m_inverse_squared'],spacing_nm=desc['spacing_nm'],
            absorbed_at_100_s_source_wt_percent=float(a['raw_value_or_range']),desorbed_at_200_s_source_wt_percent=float(d['raw_value_or_range']),
            density_input_id=desc['input_id'],absorption_input_id=a['item_id'],desorption_input_id=d['item_id'],
            comparability='Different catalysts; structural and kinetic states not simultaneous; exact mass basis and cycle uncertain; no causal regression or rho-to-rate/D law'))
    write(d4/'composition_comparison.csv',comparisons)

    pct={ds:sorted([r for r in obs if r['dataset_id']==ds],key=lambda r:float(r['H_content_value'])) for ds in sorted({r['dataset_id'] for r in obs if '-PCT-' in r['dataset_id']})}
    summaries=[];shared=[];used.add('P-H99-PCT-T');temperature=float(ps['P-H99-PCT-T']['value_or_range'])
    for ds,rs in pct.items():
        x=[float(r['H_content_value']) for r in rs];p=[float(r['reported_pressure_Pa']) for r in rs]
        assert all(float(r['T_K'])==temperature for r in rs)
        used.update(r['item_id'] for r in rs)
        summaries.append(dict(dataset_id=ds,T_K=temperature,sample_count=len(rs),duplicate_content_extra_points=len(x)-len(set(x)),content_min_source_wt_percent=min(x),content_max_source_wt_percent=max(x),reported_pressure_min_Pa=min(p),reported_pressure_max_Pa=max(p),
            equilibrium_status='Unmilled desorption explicitly not equilibrated' if ds=='H99-U-PCT-DES' else 'Observed source branch; point-level equilibration history unavailable',pressure_reference='Unconfirmed absolute/gauge; reported axis retained'))
    for branch in ['ABS','DES']:
        u=pct[f'H99-U-PCT-{branch}'];m=pct[f'H99-M20-PCT-{branch}']
        lo=max(float(u[0]['H_content_value']),float(m[0]['H_content_value']));hi=min(float(u[-1]['H_content_value']),float(m[-1]['H_content_value']))
        anchors=sorted({float(r['H_content_value']) for r in u+m if lo<=float(r['H_content_value'])<=hi})
        for x in anchors:
            ua,ub,up=bracket(u,x);ma,mb,mp=bracket(m,x)
            shared.append(dict(branch=branch,T_K=temperature,source_content_wt_percent=x,unmilled_reported_pressure_Pa=up,milled_reported_pressure_Pa=mp,
                milled_minus_unmilled_reported_pressure_Pa=mp-up,unmilled_input_IDs=';'.join(dict.fromkeys([ua['item_id'],ub['item_id']])),milled_input_IDs=';'.join(dict.fromkeys([ma['item_id'],mb['item_id']])),
                anchor_origin='Existing approved source content; no additional content grid',method='Piecewise linear in log10(reported pressure) versus source content, matching the original log pressure graph',
                uncertainty='Nominal interpolation only; not an equilibrium shift or significance estimate; extraction/measurement limits remain'))
    write(d5/'pct_branch_summary.csv',summaries);write(d5/'pct_shared_content.csv',shared)
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'svg.fonttype':'none','svg.hashsalt':'ssc-final'})
    def save(fig,path):
        fig.savefig(path.with_suffix('.png'),dpi=190,bbox_inches='tight');fig.savefig(path.with_suffix('.svg'),bbox_inches='tight',metadata={'Date':None});plt.close(fig)
    fig,axes=plt.subplots(1,2,figsize=(11.6,4.9),layout='constrained',sharey=True)
    for ax,state,title,color in zip(axes,['AM','DH'],['As milled MgH2','Dehydrided Mg'],['#24619d','#8a5d3b']):
        rows=[r for r in descriptors if r['state']==state];xx=np.arange(4);vals=[r['spacing_nm'] for r in rows]
        bars=ax.bar(xx,vals,color=color,width=.62)
        ax.set_xticks(xx,['Pure\nmilled','FeTiH','FeTiH/\nrGO','FeTiH/\nGO']);ax.set(title=title,ylabel='Geometric spacing descriptor (nm)',ylim=(0,52));ax.grid(axis='y',alpha=.18)
        for b,v in zip(bars,vals):ax.text(b.get_x()+b.get_width()/2,v+1,f'{v:.2f}',ha='center',fontsize=10)
    fig.suptitle('Phase specific dislocation descriptors from approved CMWP densities',fontsize=12)
    save(fig,output/'figures/stage04/dislocation_spacing')
    fig,axes=plt.subplots(1,2,figsize=(11.6,4.9),layout='constrained',sharey=True)
    for ax,branch,title in zip(axes,['ABS','DES'],['Observed absorption branch','Observed desorption branch']):
        for code,color,label in [('U','#747b82','Unmilled'),('M20','#245d9a','20 h milled')]:
            rr=pct[f'H99-{code}-PCT-{branch}'];x=np.array([float(r['H_content_value']) for r in rr]);y=np.array([float(r['reported_pressure_Pa']) for r in rr])/1e6
            low=np.array([float(r['digitization_bound_y_low']) for r in rr])/1e6;high=np.array([float(r['digitization_bound_y_high']) for r in rr])/1e6;dx=np.array([float(r['digitization_bound_x']) for r in rr])
            ax.errorbar(x,y,xerr=dx,yerr=[y-low,high-y],fmt='o-',color=color,markersize=3,capsize=1.7,linewidth=1.2,label=label)
        ax.set(yscale='log',xlabel='Source hydrogen content (wt%)',ylabel='Reported pressure (MPa)',title=title);ax.grid(alpha=.2,which='both');ax.legend(frameon=False)
    fig.suptitle(f'Huot observed PCT at {temperature:g} K   Unmilled desorption was not equilibrated',fontsize=12)
    save(fig,output/'figures/stage05/huot_pct_control')

    h=[
      ('H01','Milling is associated with improved finite time sorption in the selected Huot comparison','consistent','Stage03 Huot same-temperature raw curves and fixed-time comparisons','Reported specimen and source clock only; incomplete unmilled endpoints and source pressure discrepancy remain','Different initial content, particle/surface/phase and cycling states prevent an intrinsic rate or isolated-defect claim'),
      ('H02','Dislocations uniquely account for the Huot milling improvement','not distinguishable','Huot has no independent matched dislocation density measurement; P26 uses different catalyst compositions','No Huot rho-to-kinetics calibration or simultaneous working-state density','Surface area, particle geometry, phase state, activation/cycling and surface chemistry are alternative explanations'),
      ('H03','The greatest as-milled rho necessarily gives the greatest source fixed-time capacity across the P26 composites','inconsistent','rGO has the highest as-milled rho; GO has higher reported 100 s uptake and 200 s release','An unconditional descriptive ranking rule only; not a controlled causal test','Catalyst/morphology differences and structural versus sorption-state mismatch remain confounders'),
      ('H04','One global JMAK CV3 or CVD3 curve reproduces every retained P26 point within the recorded raster envelopes','inconsistent','All global fits have points outside combined extraction envelopes and structured residuals','Numerical mismatch with extraction bounds; unknown measurement uncertainty prevents a statistical rejection test','Clock/induction uncertainty, changing process stages and finite normalization capacity may affect the shape'),
      ('H05','The fitted kinetic form identifies a unique microscopic rate limiting mechanism','not distinguishable','JMAK has the lowest RMSE on six curves but retains structured residuals; fitted coefficients are whole-trace descriptors','Numerical fit preference is not independent microscopic evidence','Several coupled surface, nucleation, interface and transport processes can produce similar whole-particle traces'),
      ('H06','The selected PCT establishes a milling induced change in true equilibrium pressure or reaction enthalpy','not distinguishable','One observed isotherm at 623 K; unmilled desorption explicitly not equilibrated; no matched temperature series','C03 is an observed-pressure comparison, not an equilibrium or van\'t Hoff fit','Equilibration history, pressure reference and material/cycling state must be resolved before thermodynamic attribution')]
    write(d5/'hypotheses.csv',[dict(zip(['hypothesis_id','claim','classification','evidence','interpretation_limit','alternative_or_missing_evidence'],r)) for r in h])
    allrows={r['item_id']:r for r in obs+list(ps.values())}
    for i in used:assert rh(allrows[i])==gate['included_item_hashes'][i]
    outputs=list(d4.glob('*.csv'))+list(d5.glob('*.csv'))+list((output/'figures/stage04').glob('*'))+list((output/'figures/stage05').glob('*'))
    manifest=dict(calculations=['C03','C04','C05 evidence classification'],approval='C001 v1',approved_baseline_sha256=sha(data/'approved/baseline_C001_v1.json'),
        numerical_input_ids=sorted(used),input_record_hashes={i:rh(allrows[i]) for i in sorted(used)},assumption='A02 only for the spacing definition; PCT interpolation is a numerical comparison of existing source anchors',
        no_intrinsic_diffusivity_calculated=True,no_fitted_coefficients_adopted_as_physical_inputs=True,no_new_material_input_introduced=True,
        code_sha256=sha(Path(__file__)),python=platform.python_version(),packages={p:importlib.metadata.version(p) for p in ['numpy','matplotlib']},
        output_hashes={p.relative_to(output).as_posix():sha(p) for p in outputs})
    (d5/'run_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(dict(dislocation_states=len(descriptors),shared_content_comparisons=len(shared),pct_points=sum(len(r) for r in pct.values()),hypotheses=len(h),spacing_nm_range=[min(r['spacing_nm'] for r in descriptors),max(r['spacing_nm'] for r in descriptors)]),indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--run-root',type=Path,default=Path(__file__).resolve().parent.parent);p.add_argument('--output-root',type=Path);a=p.parse_args();main(a.run_root,a.output_root or a.run_root)
