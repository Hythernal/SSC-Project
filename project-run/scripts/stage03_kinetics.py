"""C001-approved Stage 3: source-compatible comparisons and descriptive kinetic fits."""
from pathlib import Path
import argparse,csv,json,hashlib,subprocess,sys,platform,itertools,importlib.metadata
from datetime import datetime
from zoneinfo import ZoneInfo
import numpy as np
import scipy
from scipy.optimize import least_squares,minimize_scalar
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

MODELS=['JMAK','CV3','CVD3']
COLORS={'F':'#be4040','R':'#316eb4','G':'#168567'}
NAMES={'F':'FeTiH','R':'FeTiH/rGO','G':'FeTiH/GO'}
STYLE={'JMAK':('#32256b','-'),'CV3':('#ce7b10','--'),'CVD3':('#008b96',':')}
NUMERICS=dict(nominal_tolerance=1e-11,refined_tolerance=1e-13,
              JMAK_start_exponents=[0.5,1.0,2.0],JMAK_rate_start_factors=[0.5,2.0],
              scalar_log_grid_half_width=14,scalar_grid_points=161,
              sensitivity='Eight coherent combinations of time and magnitude shifts -/0/+ raster bound, excluding the all-zero combination; no independent-point statistical sampling')
def read_csv(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def write_csv(p,rows):
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def conversion(model,t,theta):
    """theta is log(rate), plus log(n) for JMAK. Physical fractions stay in [0,1]."""
    t=np.asarray(t,dtype=float);positive=t>0
    if model=='JMAK':
        n=np.exp(np.clip(theta[1],-700,700))
        with np.errstate(over='ignore',divide='ignore',invalid='ignore'):
            z=n*(np.log(np.where(positive,t,1.0))+theta[0])
            x=-np.expm1(-np.exp(np.clip(z,-700,700)))
        return np.where(positive,np.clip(x,0,1),0.)
    k=np.exp(np.clip(theta[0],-700,700));u=k*np.maximum(t,0.)
    if model=='CV3':return 1-np.maximum(1-u,0.)**3
    if model=='CVD3':
        # Physical root of 1/3-r^2+(2/3)r^3=k*t, r=(1-X)^(1/3).
        q=.5+np.cos((2*np.pi-np.arccos(np.clip(6*np.minimum(u,1/3)-1,-1,1)))/3)
        return np.where(u>=1/3,1.,np.clip(1-q**3,0.,1.))
    raise ValueError(model)

def fit_curve(model,t,y,capacity,tol=1e-11):
    t=np.asarray(t);y=np.asarray(y);scale=1/np.median(t)
    def residual(theta):return capacity*conversion(model,t,theta)-y
    solutions=[]
    if model=='JMAK':
        for n,factor in itertools.product(NUMERICS['JMAK_start_exponents'],NUMERICS['JMAK_rate_start_factors']):
            r=least_squares(residual,np.log([scale*factor,n]),jac='3-point',
                            ftol=tol,xtol=tol,gtol=tol,max_nfev=5000)
            solutions.append((float(r.fun@r.fun),r.x,bool(r.success),float(r.optimality)))
        solutions.sort(key=lambda x:x[0]);sse,theta,success,opt=solutions[0]
        jac=least_squares(residual,theta,jac='3-point',ftol=tol,xtol=tol,gtol=tol,max_nfev=100).jac
        condition=float(np.linalg.cond(jac));multispread=max(x[0] for x in solutions)-sse
    else:
        center=np.log(scale);width=NUMERICS['scalar_log_grid_half_width']
        for _ in range(4):
            grid=np.linspace(center-width,center+width,NUMERICS['scalar_grid_points'])
            objectives=np.array([residual([x])@residual([x]) for x in grid]);i=int(np.argmin(objectives))
            if i not in [0,len(grid)-1]:break
            width*=2
        else:raise RuntimeError('Rate optimum not bracketed')
        r=minimize_scalar(lambda v:float(residual([v])@residual([v])),bounds=(grid[i-1],grid[i+1]),
                          method='bounded',options={'xatol':tol,'maxiter':2000})
        theta=np.array([r.x]);sse=float(r.fun);success=bool(r.success);opt=None;condition=1.;multispread=0.
    pred=capacity*conversion(model,t,theta)
    return dict(theta=theta,k=float(np.exp(theta[0])),n=float(np.exp(theta[1])) if model=='JMAK' else None,
                sse=sse,rmse=float(np.sqrt(sse/len(t))),success=success,optimality=opt,
                jacobian_condition=condition,multistart_sse_spread=float(multispread),prediction=pred)

def arrays(rows,magnitude=False):
    rows=sorted(rows,key=lambda r:float(r['time_s']))
    t=np.array([float(r['time_s']) for r in rows]);y=np.array([float(r['H_content_value']) for r in rows])
    low=np.array([float(r['digitization_bound_y_low']) for r in rows]);high=np.array([float(r['digitization_bound_y_high']) for r in rows])
    dt=np.array([float(r['digitization_bound_x']) for r in rows])
    if magnitude and rows[0]['branch']=='desorption':y,low,high=-y,-high,-low
    return rows,t,y,low,high,dt

def interpolate(t,y,target):
    if target<min(t) or target>max(t):return None
    return float(np.interp(target,t,y))

def crossing(t,y,threshold):
    for j in range(len(t)-1):
        if y[j]<=threshold<=y[j+1] and y[j+1]>y[j]:
            w=(threshold-y[j])/(y[j+1]-y[j])
            return float(t[j]+w*(t[j+1]-t[j])),j,j+1
    return None,None,None

def perturbations(t,y,low,high,dt):
    """Eight coherent raster stresses, not a confidence interval or exhaustive error bound."""
    for xt,yy in itertools.product([-1,0,1],[-1,0,1]):
        if xt==yy==0:continue
        yield f'time{xt:+d}_ordinate{yy:+d}',t+xt*dt,low if yy==-1 else high if yy==1 else y

def create_results(run,out,fig):
    checked=subprocess.run([sys.executable,str(run/'scripts/validate_inputs.py'),'--require-calculation-approval'],capture_output=True,text=True,encoding='utf-8')
    if checked.returncode:raise RuntimeError(checked.stdout+checked.stderr)
    gate=json.loads((run/'01_input_data/consolidated_review.json').read_text())
    assert gate['status']=='approved' and set(['C01','C02'])<=set(gate['proposed_calculations'])
    source=run/'01_input_data/approved';obs=read_csv(source/'observations.csv');param={r['item_id']:r for r in read_csv(source/'parameters.csv')}
    assert all(r['approval_status']=='approved' for r in obs+list(param.values()))
    out.mkdir(parents=True,exist_ok=True);fig.mkdir(parents=True,exist_ok=True)
    groups={key:[r for r in obs if r['dataset_id']==key] for key in sorted({r['dataset_id'] for r in obs if r['time_s']})}
    fixed=[];numerical_ids=set();context_ids={'P-H99-MILL-T','P26-T','P26-PABS','P26-PDES','P26-MILL','P26-CAT','P26-PURITY','P26-BPR','P26-R-CARBON','P26-G-CARBON'}
    for branch,temp,times in [('ABS',573,[100,500,1500]),('DES',623,[500,700])]:
        pairs={code:arrays(groups[f'H99-{code}-{branch}-{temp}']) for code in ['U','M20']}
        for target in times:
            row=dict(branch=branch,T_K=temp,time_s=target,capacity_unit='source wt% with source mass denominator unconfirmed')
            values={};sensitivity={}
            for code,(rr,t,y,lo,hi,dt) in pairs.items():
                value=interpolate(t,y,target);assert value is not None
                candidates=[interpolate(tt,yy,target) for _,tt,yy in perturbations(t,y,lo,hi,dt)]
                assert all(v is not None for v in candidates)
                j=np.searchsorted(t,target);j=min(max(j,1),len(t)-1)
                ids=[rr[j-1]['item_id'],rr[j]['item_id']];numerical_ids.update(r['item_id'] for r in rr)
                row.update({f'{code}_value_wt_percent':value,f'{code}_SI_source_basis_fraction':value/100,
                            f'{code}_raster_stress_min_wt_percent':min([value]+candidates),f'{code}_raster_stress_max_wt_percent':max([value]+candidates),
                            f'{code}_bracketing_input_IDs':';'.join(ids)})
                values[code]=value;sensitivity[code]=candidates
            row['milled_minus_unmilled_wt_percentage_points']=values['M20']-values['U']
            row['signed_difference_stress_min']=min(sensitivity['M20'])-max(sensitivity['U'])
            row['signed_difference_stress_max']=max(sensitivity['M20'])-min(sensitivity['U'])
            row['interpretation_limit']='Signed source content/change only; no zero-initial-content correction, equilibrium endpoint or intrinsic D'
            fixed.append(row)
    write_csv(out/'huot_fixed_time.csv',fixed)

    metrics=[];fits=[];residuals=[];stress=[];internal={};refined_checks=[]
    for ds,rs in groups.items():
        if not ds.startswith('P26-'):continue
        rr,t,y,lo,hi,dt=arrays(rs,magnitude=True);code=ds.split('-')[1];branch=ds.split('-')[2]
        cp=param[f'P26-{code}-{branch}-MAX'];capacity=float(cp['raw_value_or_range']);numerical_ids.add(cp['item_id']);numerical_ids.update(r['item_id'] for r in rr)
        fixed_key=f'P26-{code}-{branch}-'+('100S' if branch=='ABS' else '200S');reported=param[fixed_key];numerical_ids.add(fixed_key)
        source_fixed=float(reported['raw_value_or_range']);fixed_t=100 if branch=='ABS' else 200
        metric=dict(dataset_id=ds,composition=NAMES[code],branch=branch,T_K=float(param['P26-T']['value_or_range']),reported_pressure_Pa=float(param['P26-PABS' if branch=='ABS' else 'P26-PDES']['value_or_range']),
                    pressure_reference='unconfirmed absolute/gauge',source_maximum_wt_percent=capacity,capacity_input_id=cp['item_id'],
                    normalization='magnitude/source Table 2 finite-experiment maximum; equilibrium not established',
                    first_retained_time_s=float(t[0]),last_retained_time_s=float(t[-1]),sample_count=len(t),
                    source_fixed_time_s=fixed_t,source_fixed_capacity_wt_percent=source_fixed,source_fixed_input_id=fixed_key,
                    trace_interpolated_fixed_capacity_wt_percent=interpolate(t,y,fixed_t),
                    trace_minus_table_fixed_capacity_wt_percentage_points=interpolate(t,y,fixed_t)-source_fixed,
                    trace_maximum_minus_table_maximum_wt_percentage_points=float(max(y)-capacity),
                    points_above_normalization_capacity=int(np.sum(y>capacity)),induction_time_s='',induction_status='not measured/fitted; source clock retained')
        for name,fraction in [('t50',.5),('t90',.9)]:
            value,j,k=crossing(t,y,capacity*fraction)
            candidates=[crossing(tt,yy,capacity*fraction)[0] for _,tt,yy in perturbations(t,y,lo,hi,dt)]
            finite=[v for v in [value]+candidates if v is not None]
            metric[name+'_s']=value if value is not None else ''
            metric[name+'_raster_stress_min_s']=min(finite) if finite else ''
            metric[name+'_raster_stress_max_s']=max(finite) if finite else ''
            metric[name+'_input_IDs']=';'.join([rr[j]['item_id'],rr[k]['item_id']]) if value is not None else ''
            metric[name+'_all_stresses_bracketed']=all(v is not None for v in candidates)
        metrics.append(metric)
        for model in MODELS:
            fit=fit_curve(model,t,y,capacity);refined=fit_curve(model,t,y,capacity,tol=NUMERICS['refined_tolerance'])
            pred=fit['prediction'];theta=fit['theta'];sgn=1 if branch=='ABS' else -1
            allfits=[fit]
            for name,tt,yy in perturbations(t,y,lo,hi,dt):
                f=fit_curve(model,tt,yy,capacity);allfits.append(f)
                stress.append(dict(dataset_id=ds,model=model,stress_case=name,rate_s_inverse=f['k'],n=f['n'] if f['n'] is not None else '',RMSE_wt_percentage_points=f['rmse'],success=f['success'],interpretation='Coherent raster extraction stress; not measurement uncertainty or a confidence interval'))
            pred_low=capacity*conversion(model,np.maximum(t-dt,0),theta);pred_high=capacity*conversion(model,t+dt,theta)
            outside=(pred_high<lo)|(pred_low>hi)
            residual=y-pred
            fits.append(dict(dataset_id=ds,model=model,rate_symbol='K' if model=='JMAK' else 'kCV' if model=='CV3' else 'kCVD',
                rate_s_inverse=fit['k'],n=fit['n'] if fit['n'] is not None else '',free_parameter_count=2 if model=='JMAK' else 1,
                RMSE_wt_percentage_points=fit['rmse'],RMSE_fraction_of_source_maximum=fit['rmse']/capacity,SSE_wt_percentage_points_squared=fit['sse'],max_abs_residual_wt_percentage_points=float(max(abs(residual))),
                sample_count=len(t),first_fit_time_s=float(t[0]),last_fit_time_s=float(t[-1]),normalization_capacity_wt_percent=capacity,
                points_outside_combined_raster_envelopes=int(sum(outside)),solver_success=fit['success'],
                multistart_SSE_spread=fit['multistart_sse_spread'],local_log_parameter_Jacobian_condition=fit['jacobian_condition'],
                refined_prediction_max_difference_wt_percentage_points=float(max(abs(pred-refined['prediction']))),
                rate_raster_stress_min_s_inverse=min(f['k'] for f in allfits),rate_raster_stress_max_s_inverse=max(f['k'] for f in allfits),
                n_raster_stress_min=min(f['n'] for f in allfits) if model=='JMAK' else '',n_raster_stress_max=max(f['n'] for f in allfits) if model=='JMAK' else '',
                uncertainty_status='Raster stress range only; no experimental confidence interval',
                coefficient_status='fitted result; not approved as a downstream physical-model input',
                adequacy='Lowest RMSE is descriptive; residuals and envelope mismatches remain; no unique mechanism inference'))
            for i,r in enumerate(rr):
                residuals.append(dict(item_id=r['item_id'],dataset_id=ds,model=model,time_s=float(t[i]),raw_signed_source_wt_percent=sgn*float(y[i]),
                    prediction_signed_wt_percent=sgn*float(pred[i]),residual_signed_wt_percentage_points=sgn*float(residual[i]),
                    magnitude_conversion=float(y[i]/capacity),prediction_conversion=float(pred[i]/capacity),
                    source_capacity_input_id=cp['item_id'],time_raster_bound_s=float(dt[i]),raw_signed_raster_low_wt_percent=float(r['digitization_bound_y_low']),raw_signed_raster_high_wt_percent=float(r['digitization_bound_y_high']),
                    outside_combined_raster_envelope=bool(outside[i])))
            internal[(ds,model)]=(fit,capacity)
            refined_checks.append(float(max(abs(pred-refined['prediction']))))
    write_csv(out/'p26_metrics.csv',metrics);write_csv(out/'kinetic_fits.csv',fits);write_csv(out/'fit_residuals.csv',residuals);write_csv(out/'raster_sensitivity.csv',stress)

    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'svg.fonttype':'none','svg.hashsalt':'ssc-stage03'})
    def save(name,f):
        f.savefig(fig/(name+'.png'),dpi=180,bbox_inches='tight');f.savefig(fig/(name+'.svg'),bbox_inches='tight',metadata={'Date':None,'Creator':'SSC Mg-MgH2 Stage 3'});plt.close(f)
    f,axes=plt.subplots(1,2,figsize=(11,4.4),layout='constrained')
    for ax,branch,temp,title in zip(axes,['ABS','DES'],[573,623],['Absorption at 573 K','Desorption at 623 K']):
        for code,color,label in [('U','#737b83','Unmilled'),('M20','#235a9e','20 h milled')]:
            rr,t,y,lo,hi,dt=arrays(groups[f'H99-{code}-{branch}-{temp}'])
            ax.fill_between(t,lo,hi,color=color,alpha=.13)
            ax.plot(t,y,'o-',color=color,label=label,markersize=3,linewidth=1.4)
        ax.set(title=title,xlabel='Source time (s)',ylabel='Source H content (wt%)' if branch=='ABS' else 'Signed source H change (wt%)')
        ax.grid(alpha=.18);ax.legend(frameon=False)
    f.suptitle('Huot (1999): approved same-temperature comparisons',fontsize=13)
    save('huot_reference_comparison',f)
    for kind in ['fits','residuals']:
        f,axes=plt.subplots(2,3,figsize=(13,7.8),layout='constrained')
        for ri,branch in enumerate(['ABS','DES']):
            for ci,code in enumerate(['F','R','G']):
                ax=axes[ri,ci];ds=f'P26-{code}-{branch}';rr,t,y,lo,hi,dt=arrays(groups[ds],magnitude=True);sgn=1 if branch=='ABS' else -1
                if kind=='fits':
                    ax.errorbar(t,sgn*y,xerr=dt,yerr=np.vstack([y-lo,hi-y]) if sgn==1 else np.vstack([hi-y,y-lo]),fmt='o',color=COLORS[code],markersize=3,elinewidth=.6,capsize=1.5,label='Digitized source')
                else:ax.axhline(0,color='#646b70',linewidth=.8)
                for model in MODELS:
                    fit,capacity=internal[(ds,model)];color,style=STYLE[model]
                    if kind=='fits':
                        grid=np.linspace(t[0],t[-1],400);yy=sgn*capacity*conversion(model,grid,fit['theta'])
                        ax.plot(grid,yy,style,color=color,linewidth=1.6,label=model)
                    else:
                        ax.plot(t,sgn*(y-fit['prediction']),'o'+style,color=color,linewidth=1.1,markersize=2.6,label=model)
                ax.set(title=NAMES[code]+' / '+('absorption' if branch=='ABS' else 'desorption'),xlabel='Source time (s)',
                       ylabel='Signed source H change (wt%)' if kind=='fits' else 'Source minus fit (wt% points)')
                ax.grid(alpha=.18)
                if ri==0 and ci==0:ax.legend(frameon=False,fontsize=8)
        f.suptitle('Paramonov (2026b), 573 K: '+('original-scale descriptive fits' if kind=='fits' else 'residuals at every retained sample'),fontsize=13)
        save('p26_'+kind,f)

    used=sorted(numerical_ids|context_ids)
    all_approved={r['item_id']:r for r in obs+list(param.values())}
    def recordhash(r):return hashlib.sha256(json.dumps({k:v for k,v in r.items() if k!='approval_status'},sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
    for item in used:assert recordhash(all_approved[item])==gate['included_item_hashes'][item]
    manifest=dict(stage=3,calculation_ids=['C01','C02'],approval_id='C001 v1',created_on_local=datetime.now(ZoneInfo('Europe/Warsaw')).isoformat(timespec='seconds'),
        approved_baseline_sha256=sha(source/'baseline_C001_v1.json'),approved_input_files={p.name:sha(p) for p in [source/'parameters.csv',source/'observations.csv',source/'assumptions.csv']},
        input_ids=used,input_record_hashes={i:recordhash(all_approved[i]) for i in used},used_assumptions=['A01','A03','A04','A05'],
        numerical_controls=NUMERICS,numerical_convergence_max_prediction_difference_wt_percentage_points=max(refined_checks),
        python=platform.python_version(),packages={p:importlib.metadata.version(p) for p in ['numpy','scipy','matplotlib','contourpy','cycler','fonttools','kiwisolver','packaging','Pillow','pyparsing','python-dateutil','tzdata']},
        code_sha256=sha(Path(__file__)),fitted_parameters_reused_as_physical_inputs=False,
        output_files={str(p.relative_to(out)) if p.is_relative_to(out) else 'figures/'+p.name:sha(p) for p in list(out.glob('*.csv'))+list(fig.glob('*'))},
        software_references=['https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.least_squares.html','https://docs.scipy.org/doc/scipy/reference/generated/scipy.optimize.minimize_scalar.html'])
    (out/'run_manifest.json').write_text(json.dumps(manifest,indent=2)+'\n',encoding='utf-8')
    (out/'requirements.txt').write_text('\n'.join(f'{p}=={version}' for p,version in manifest['packages'].items())+'\n',encoding='utf-8')
    print(json.dumps(dict(stage=3,huot_comparisons=len(fixed),p26_curves=len(metrics),model_fits=len(fits),raster_stress_fits=len(stress),max_convergence_difference=max(refined_checks)),indent=2))

if __name__=='__main__':
    parser=argparse.ArgumentParser(description=__doc__);parser.add_argument('--run-root',type=Path,default=Path(__file__).resolve().parent.parent)
    parser.add_argument('--results-dir',type=Path);parser.add_argument('--figures-dir',type=Path);args=parser.parse_args()
    create_results(args.run_root,args.results_dir or args.run_root/'results/stage03',args.figures_dir or args.run_root/'figures/stage03')
