"""C201-C203: approved reference analysis and elastic PCT scenarios; no F001 reuse."""
from pathlib import Path
import argparse,csv,json,hashlib,itertools,subprocess,sys,platform,importlib.metadata
from datetime import datetime,timezone
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from scipy.optimize import least_squares
from stage03_kinetics import fit_curve,conversion,arrays,perturbations

def read(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def write(p,rows):
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def dump(p,o):p.write_text(json.dumps(o,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')

def vrh(C):
    S=np.linalg.inv(C);diag=sum(C[i,i] for i in range(3));off=C[0,1]+C[0,2]+C[1,2]
    bv=(diag+2*off)/9;gv=(diag-off+3*sum(C[i,i] for i in range(3,6)))/15
    sd=sum(S[i,i] for i in range(3));so=S[0,1]+S[0,2]+S[1,2]
    br=1/(sd+2*so);gr=15/(4*(sd-so)+3*sum(S[i,i] for i in range(3,6)))
    b=(bv+br)/2;g=(gv+gr)/2;nu=(3*b-2*g)/(2*(3*b+g))
    return dict(B_V_Pa=bv,B_R_Pa=br,B_H_Pa=b,G_V_Pa=gv,G_R_Pa=gr,G_H_Pa=g,nu=nu,minimum_stiffness_eigenvalue_Pa=float(np.linalg.eigvalsh(C).min()))

def line_energy(rho,G,b,nu,edge,core):
    if rho==0:return 0.,float('inf')
    ratio=1/(core*b*np.sqrt(rho))
    if not ratio>1:raise ValueError('Outer cutoff must exceed core radius')
    return float(G*b*b*rho/(4*np.pi*(1-edge*nu))*np.log(ratio)),float(ratio)

def main(run):
    gate=subprocess.run([sys.executable,'-B',str(run/'scripts/verify_C002.py'),'--require-approval'],capture_output=True,text=True,encoding='utf-8');assert gate.returncode==0,gate.stdout+gate.stderr
    data=run/'01_input_data/approved/C002_v1';out=run/'results/C002_reference';figs=run/'figures/C002_reference';out.mkdir(exist_ok=True);figs.mkdir(exist_ok=True)
    params={r['input_id']:r for r in read(data/'parameters.csv')};assum={r['input_id']:json.loads(r['proposed_values']) for r in read(data/'assumptions.csv')};obs=read(data/'huot_observations.csv')
    assert all(r['approval_status']=='approved' for r in params.values())
    value=lambda k:float(params[k]['SI_value'])
    groups={k:sorted([r for r in obs if r['dataset_id']==k],key=lambda r:float(r['time_s'] or r['H_content_value'])) for k in {r['dataset_id'] for r in obs}}
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'svg.fonttype':'none','svg.hashsalt':'C002-reference-v1'})
    def save(name,f):
        f.savefig(figs/(name+'.png'),dpi=180,bbox_inches='tight');f.savefig(figs/(name+'.svg'),bbox_inches='tight',metadata={'Date':None,'Creator':'SSC C002 approved analysis'});plt.close(f)
    f,axs=plt.subplots(1,2,figsize=(10.8,4.2),layout='constrained')
    for ax,branch,temp in zip(axs,['ABS','DES'],[573,623]):
        for code,color,label in [('U','#616b77','Unmilled'),('M20','#137b87','20 h milled')]:
            rr,t,y,lo,hi,dt=arrays(groups[f'H99-{code}-{branch}-{temp}'])
            ax.fill_between(t,lo,hi,color=color,alpha=.13);ax.errorbar(t,y,xerr=dt,fmt='o-',markersize=3,linewidth=1.2,elinewidth=.5,color=color,label=label)
        ax.set(title=f'{"Absorption" if branch=="ABS" else "Desorption"} at {temp} K',xlabel='Source time (s)',ylabel='Source H content (wt%)' if branch=='ABS' else 'Signed source H change (wt%)');ax.grid(alpha=.17);ax.legend(frameon=False)
    save('01_measured_kinetics',f)
    # Baseline fits calibrate only the unmilled 623 K desorption data.
    rr,t,y,lo,hi,dt=arrays(groups['H99-U-DES-623'],magnitude=True)
    fits=[];residual=[];stresses=[];fit_objects={};refined=[]
    for ci,C in enumerate(assum['C002-A19'],1):
        for oi,y0 in enumerate(assum['C002-A21']):
            for model in assum['C002-A23']['models']:
                fit_id=f'F001-{model}-C{ci}-O{oi}';fit=fit_curve(model,t,y-y0,C-y0);fine=fit_curve(model,t,y-y0,C-y0,tol=1e-13)
                prediction=y0+fit['prediction'];predfine=y0+fine['prediction'];difference=float(max(abs(prediction-predfine)));refined.append(difference)
                theta=fit['theta'];allfits=[fit]
                for name,tt,yy in perturbations(t,y,lo,hi,dt):
                    z=fit_curve(model,tt,yy-y0,C-y0);allfits.append(z);stresses.append(dict(fit_id=fit_id,stress_case=name,K_s_inverse=z['k'],n=z['n'] if z['n'] is not None else '',RMSE_source_wt_percentage_points=z['rmse'],solver_success=z['success'],limit='Coherent raster extraction stress; not experimental confidence interval'))
                scaled_lo=y0+(C-y0)*conversion(model,np.maximum(t-dt,0),theta);scaled_hi=y0+(C-y0)*conversion(model,t+dt,theta)
                outside=(scaled_hi<lo)|(scaled_lo>hi)
                if model=='JMAK':
                    jac=least_squares(lambda z:y0+(C-y0)*conversion(model,t,z)-y,theta,jac='3-point',ftol=1e-12,xtol=1e-12,gtol=1e-12).jac
                    gram=np.linalg.pinv(jac.T@jac);corr=float(gram[0,1]/np.sqrt(gram[0,0]*gram[1,1]))
                else:corr=''
                row=dict(fit_id=fit_id,dataset_id='H99-U-DES-623',model=model,capacity_proxy_source_wt_percent=C,initial_release_offset_source_wt_percent=y0,K_s_inverse=fit['k'],n=fit['n'] if fit['n'] is not None else '',RMSE_source_wt_percentage_points=fit['rmse'],SSE_source_wt_percentage_points_squared=fit['sse'],max_abs_residual_source_wt_percentage_points=float(max(abs(y-prediction))),sample_count=len(t),first_calibration_time_s=float(t[0]),last_calibration_time_s=float(t[-1]),solver_success=fit['success'],local_log_parameter_condition=fit['jacobian_condition'],local_logK_logn_correlation=corr,points_outside_combined_raster_envelope=int(sum(outside)),refined_prediction_max_difference=difference,K_raster_stress_min=min(z['k'] for z in allfits),K_raster_stress_max=max(z['k'] for z in allfits),n_raster_stress_min=min(z['n'] for z in allfits) if model=='JMAK' else '',n_raster_stress_max=max(z['n'] for z in allfits) if model=='JMAK' else '',calibration_input_ids=';'.join(r['item_id'] for r in rr),endpoint_assumption_ids='C002-A19;C002-A20;C002-A21',adoption_status='RESULT ONLY; pending F001',interpretation='Conditional apparent rate under assumed endpoints; not atomic diffusivity or independently identified mechanism')
                fits.append(row);fit_objects[fit_id]=(fit,C,y0)
                for j,r in enumerate(rr):residual.append(dict(fit_id=fit_id,input_id=r['item_id'],time_s=float(t[j]),observed_signed_source_wt_percent=-float(y[j]),fitted_signed_source_wt_percent=-float(prediction[j]),residual_observed_minus_fitted_source_percentage_points=float(prediction[j]-y[j]),outside_combined_raster_envelope=bool(outside[j])))
    write(out/'kinetic_fits.csv',fits);write(out/'kinetic_residuals.csv',residual);write(out/'kinetic_raster_stress.csv',stresses)
    f,axs=plt.subplots(1,2,figsize=(10.8,4.3),layout='constrained')
    styles={'JMAK':('#413473','-'),'CV3':('#c47b15','--'),'CVD3':('#168287',':')}
    for ax in axs:ax.grid(alpha=.18);ax.set_xlabel('Source time (s)')
    axs[0].errorbar(t,-y,xerr=dt,yerr=np.array([hi-y,y-lo]),fmt='o',color='#293746',markersize=4,label='Unmilled measured')
    for model in assum['C002-A23']['models']:
        color,ls=styles[model];preds=[]
        for ci,oi in itertools.product([1,2],[0,1]):
            fit,C,y0=fit_objects[f'F001-{model}-C{ci}-O{oi}'];tt=np.linspace(t[0],t[-1],220);preds.append(-(y0+(C-y0)*conversion(model,tt,fit['theta'])))
        axs[0].fill_between(tt,np.min(preds,axis=0),np.max(preds,axis=0),color=color,alpha=.14);axs[0].plot(tt,preds[0],ls,color=color,label=model+'; endpoint range shaded')
        row=[r for r in residual if r['fit_id']==f'F001-{model}-C1-O0'];axs[1].plot(t,[r['residual_observed_minus_fitted_source_percentage_points'] for r in row],'o'+ls,color=color,label=model)
    axs[0].set(title='Reference fits: 623 K desorption',ylabel='Signed source H change (wt%)');axs[0].legend(frameon=False,fontsize=8)
    axs[1].axhline(0,color='#777',linewidth=.7);axs[1].set(title='Residuals: capacity C1, offset O0',ylabel='Observed - fitted (percentage points)');axs[1].legend(frameon=False)
    save('02_reference_fits',f)
    # Phase properties from approved raw inputs: no fitted material parameter is adopted here.
    C11=value('C002-MG-C11');C33=value('C002-MG-C33');C44=value('C002-MG-C44');C12=value('C002-MG-C12');C13=value('C002-MG-C13')
    stiffness=np.array([[C11,C12,C13,0,0,0],[C12,C11,C13,0,0,0],[C13,C13,C33,0,0,0],[0,0,0,C44,0,0],[0,0,0,0,C44,0],[0,0,0,0,0,(C11-C12)/2]])
    mg=vrh(stiffness);NA=value('C002-NA');R=NA*value('C002-KB');am=value('C002-MG-A');cm=value('C002-MG-C');ah=value('C002-HYD-A');ch=value('C002-HYD-C')
    Vm=NA*np.sqrt(3)/2*am*am*cm/2;Vh=NA*ah*ah*ch/2
    phase=[dict(phase='Mg hcp',G_Pa=mg['G_H_Pa'],nu=mg['nu'],molar_volume_m3_per_mol_reaction=Vm,B_Pa=mg['B_H_Pa'],candidate_b_m=am,method='VRH stiffness tensor; fixed approved lattice and candidate basal b=a'),dict(phase='MgH2 rutile',G_Pa=value('C002-HYD-G'),nu=value('C002-HYD-NU'),molar_volume_m3_per_mol_reaction=Vh,B_Pa='',candidate_b_m=ch,method='Reported Hill G/nu; fixed approved lattice and candidate <001> b=c')]
    write(out/'derived_phase_properties.csv',phase)
    # Reference PCT data retain separate branch qualifications and pressure-convention cases.
    pct=[r for r in obs if '-PCT-' in r['dataset_id']];reference=[];T=623.;pstd=assum['C002-A13'][0]
    for offset in assum['C002-A11']:
        for r in pct:
            p=float(r['reported_pressure_Pa'])+offset;pl=float(r['digitization_bound_y_low'])+offset;ph=float(r['digitization_bound_y_high'])+offset
            reference.append(dict(input_id=r['item_id'],dataset_id=r['dataset_id'],branch=r['branch'],T_K=T,source_content_wt_percent=float(r['H_content_value']),reported_pressure_Pa=float(r['reported_pressure_Pa']),assumed_pressure_offset_Pa=offset,absolute_pressure_Pa=p,relative_gas_mu_J_per_mol_H2=R*T*np.log(p/pstd),mu_raster_low_J_per_mol_H2=R*T*np.log(pl/pstd),mu_raster_high_J_per_mol_H2=R*T*np.log(ph/pstd),qualification='Unmilled desorption is not equilibrated' if r['dataset_id']=='H99-U-PCT-DES' else 'Observed branch; absorption is a provisional equilibrium proxy only'))
    write(out/'reference_PCT.csv',reference)
    ref=groups['H99-U-PCT-ABS'];xx=np.array([float(r['H_content_value']) for r in ref]);pp=np.array([float(r['reported_pressure_Pa']) for r in ref])
    f,axs=plt.subplots(1,2,figsize=(10.8,4.3),layout='constrained')
    for ds,color,ls,label in [('H99-U-PCT-ABS','#596572','-','Unmilled absorption'),('H99-U-PCT-DES','#9a7247','--','Unmilled desorption; not equilibrium'),('H99-M20-PCT-ABS','#147f87','-','Milled absorption'),('H99-M20-PCT-DES','#497cb4','--','Milled desorption')]:
        rs=groups[ds];x=np.array([float(r['H_content_value']) for r in rs]);p=np.array([float(r['reported_pressure_Pa']) for r in rs]);loP=np.array([float(r['digitization_bound_y_low']) for r in rs]);hiP=np.array([float(r['digitization_bound_y_high']) for r in rs])
        axs[0].fill_between(x,loP/1e6,hiP/1e6,color=color,alpha=.09);axs[0].plot(x,p/1e6,'o'+ls,color=color,markersize=3,label=label)
        if ds=='H99-U-PCT-ABS':
            for offset,color2 in zip(assum['C002-A11'],['#413473','#c47b15']):axs[1].plot(x,R*T*np.log((p+offset)/pstd)/1000,'o-',color=color2,markersize=3,label=f'Pressure offset {offset/1000:g} kPa')
    axs[0].set(yscale='log',xlabel='Source H content (wt%)',ylabel='Reported pressure (MPa)',title='Measured PCT branches at 623 K');axs[0].legend(frameon=False,fontsize=7.6)
    axs[1].set(xlabel='Source H content (wt%)',ylabel='Relative gas chemical potential (kJ/mol H2)',title='Unmilled absorption: ideal-gas profile');axs[1].legend(frameon=False,fontsize=8)
    for ax in axs:ax.grid(alpha=.18)
    save('03_reference_thermodynamics',f)
    maincfg=dict(rho_ref=5e14,ratio=1.,edge=.5,core=1.,Mg_scale=1.,H_scale=1.)
    configs=[('main',maincfg)]
    for field,values in [('rho_ref',assum['C002-A02']),('ratio',assum['C002-A03']),('edge',assum['C002-A04']),('core',assum['C002-A05']),('Mg_scale',assum['C002-A06']),('H_scale',assum['C002-A06'])]:
        for v in values:
            if v!=maincfg[field]:configs.append((f'{field}={v:g}',dict(maincfg,**{field:v})))
    scenarios=[];predictions=[];comparisons=[]
    target=groups['H99-M20-PCT-ABS']
    for label,cfg in configs:
        for rho in assum['C002-A01']:
            rm=cfg['ratio']*rho;rmref=cfg['ratio']*cfg['rho_ref']
            uh,cutH=line_energy(rho,value('C002-HYD-G')*cfg['H_scale'],ch,value('C002-HYD-NU'),cfg['edge'],cfg['core'])
            um,cutM=line_energy(rm,mg['G_H_Pa']*cfg['Mg_scale'],am,mg['nu'],cfg['edge'],cfg['core'])
            uhr,_=line_energy(cfg['rho_ref'],value('C002-HYD-G')*cfg['H_scale'],ch,value('C002-HYD-NU'),cfg['edge'],cfg['core'])
            umr,_=line_energy(rmref,mg['G_H_Pa']*cfg['Mg_scale'],am,mg['nu'],cfg['edge'],cfg['core'])
            dg=(Vh*uh-Vm*um)-(Vh*uhr-Vm*umr);factor=float(np.exp(dg/(R*T)));sid=f'TH-{len(scenarios)+1:03d}'
            sr=dict(scenario_id=sid,variation=label,T_K=T,rho_H_m_inverse_squared=rho,rho_Mg_m_inverse_squared=rm,reference_rho_H_m_inverse_squared=cfg['rho_ref'],rho_Mg_to_rho_H_ratio=cfg['ratio'],edge_fraction=cfg['edge'],core_cutoff_over_b=cfg['core'],Mg_stiffness_scale=cfg['Mg_scale'],MgH2_stiffness_scale=cfg['H_scale'],MgH2_energy_J_per_m3=uh,Mg_energy_J_per_m3=um,delta_g_form_J_per_mol_H2=dg,log_fugacity_shift=dg/(R*T),pressure_ratio_to_reference=factor,hydride_cutoff_ratio=cutH if rho else '',metal_cutoff_ratio=cutM if rm else '',interpretation='Approved conditional elastic stored-energy scenario; no measured Huot defect density')
            scenarios.append(sr)
            for offset in assum['C002-A11']:
                for r in ref:
                    p0=float(r['reported_pressure_Pa'])+offset;pnew=p0*factor
                    predictions.append(dict(scenario_id=sid,variation=label,baseline_input_id=r['item_id'],T_K=T,rho_H_m_inverse_squared=rho,source_content_wt_percent=float(r['H_content_value']),pressure_offset_Pa=offset,reference_absolute_pressure_Pa=p0,predicted_absolute_pressure_Pa=pnew,delta_g_form_J_per_mol_H2=dg))
                for r in target:
                    x=float(r['H_content_value'])
                    if not xx[0]<=x<=xx[-1]:continue
                    j=int(np.searchsorted(xx,x));j=min(max(j,1),len(xx)-1)
                    refp=float(np.exp(np.interp(x,xx,np.log(pp+offset))));pred=refp*factor;observed=float(r['reported_pressure_Pa'])+offset
                    comparisons.append(dict(scenario_id=sid,variation=label,target_input_id=r['item_id'],baseline_bracket_ids=ref[j-1]['item_id']+';'+ref[j]['item_id'],source_content_wt_percent=x,pressure_offset_Pa=offset,predicted_absolute_pressure_Pa=pred,observed_absolute_pressure_Pa=observed,log_pressure_residual_observed_minus_predicted=np.log(observed/pred),source_raster_low_absolute_Pa=float(r['digitization_bound_y_low'])+offset,source_raster_high_absolute_Pa=float(r['digitization_bound_y_high'])+offset,limit='No extrapolation; nominal residual, not experimental confidence or independent proof of dislocation causality'))
    write(out/'thermo_scenarios.csv',scenarios);write(out/'predicted_PCT.csv',predictions);write(out/'PCT_comparison.csv',comparisons)
    f,axs=plt.subplots(1,2,figsize=(10.8,5.1),layout='constrained')
    colors=plt.cm.viridis(np.linspace(.08,.92,len(assum['C002-A01'])))
    for ax,offset in zip(axs,assum['C002-A11']):
        xplot=np.linspace(xx[0],xx[-1],240);base=np.exp(np.interp(xplot,xx,np.log(pp+offset)))
        for row,col in zip([r for r in scenarios if r['variation']=='main'],colors):ax.plot(xplot,base*row['pressure_ratio_to_reference']/1e6,color=col,label=f"rho={row['rho_H_m_inverse_squared']:.3g} m^-2")
        ax.plot(xx,(pp+offset)/1e6,'ko',ms=3,label='Unmilled absorption proxy')
        ax.plot([float(r['H_content_value']) for r in target],[(float(r['reported_pressure_Pa'])+offset)/1e6 for r in target],'s',mfc='none',color='#be4b32',ms=4,label='Milled absorption: comparison')
        ax.set(title=f'623 K; assumed offset {offset/1000:g} kPa',xlabel='Source H content (wt%)',ylabel='Absolute pressure under convention (MPa)',yscale='log');ax.grid(alpha=.18)
    f.legend(*axs[0].get_legend_handles_labels(),loc='outside lower center',ncol=4,frameon=False,fontsize=8)
    f.suptitle('Elastic dislocation scenarios: other inputs fixed at main approved values',fontsize=12)
    save('04_defect_PCT_predictions',f)
    f,axs=plt.subplots(1,2,figsize=(10.8,4.3),layout='constrained')
    for label,cfg in configs:
        rs=[r for r in scenarios if r['variation']==label];x=np.array([r['rho_H_m_inverse_squared']/1e15 for r in rs]);y=np.array([r['delta_g_form_J_per_mol_H2'] for r in rs]);ax=axs[0] if label=='main' or label.startswith(('rho_ref','ratio')) else axs[1]
        ax.plot(x,y,'o-',ms=3,linewidth=2 if label=='main' else 1.1,label=label)
    for ax in axs:ax.axhline(0,color='#666',linewidth=.7);ax.grid(alpha=.17);ax.set(xlabel='Hypothetical MgH2 dislocation density (10^15 m^-2)',ylabel='Formation free-energy correction (J/mol H2)');ax.legend(frameon=False,fontsize=7)
    axs[0].set_title('Reference and metal-density assumptions');axs[1].set_title('Character, core and stiffness sensitivity')
    save('05_defect_energy_sensitivity',f)
    # Compact summary is a result, not an additional model input.
    jmak=[r for r in fits if r['model']=='JMAK'];mainstates=[r for r in scenarios if r['variation']=='main'];baseline_log_errors=[r['log_pressure_residual_observed_minus_predicted'] for r in comparisons if r['scenario_id']==next(s['scenario_id'] for s in mainstates if s['rho_H_m_inverse_squared']==5e14) and r['pressure_offset_Pa']==0]
    summary=dict(status='C201_C202_C203_COMPLETE',reference_fits=len(fits),JMAK_K_range_s_inverse=[min(r['K_s_inverse'] for r in jmak),max(r['K_s_inverse'] for r in jmak)],JMAK_n_range=[min(r['n'] for r in jmak),max(r['n'] for r in jmak)],JMAK_RMSE_range=[min(r['RMSE_source_wt_percentage_points'] for r in jmak),max(r['RMSE_source_wt_percentage_points'] for r in jmak)],JMAK_outside_raster_counts=[r['points_outside_combined_raster_envelope'] for r in jmak],main_density_free_energy_range_J_per_mol_H2=[min(r['delta_g_form_J_per_mol_H2'] for r in mainstates),max(r['delta_g_form_J_per_mol_H2'] for r in mainstates)],main_density_pressure_ratio_range=[min(r['pressure_ratio_to_reference'] for r in mainstates),max(r['pressure_ratio_to_reference'] for r in mainstates)],all_one_factor_free_energy_range_J_per_mol_H2=[min(r['delta_g_form_J_per_mol_H2'] for r in scenarios),max(r['delta_g_form_J_per_mol_H2'] for r in scenarios)],scenario_count=len(scenarios),target_PCT_points_in_overlap=len(baseline_log_errors),baseline_absorption_log_pressure_RMSE=float(np.sqrt(np.mean(np.array(baseline_log_errors)**2))),gas_constant_J_per_mol_K=R,phase_properties=phase,pressure_reference='Both approved absolute/gauge-offset interpretations retained',kinetic_prediction_status='NOT RUN: pending F001 adoption of actual fitted coefficients',ball_milled_fit_calibration=False,thermal_limit='No new enthalpy/entropy, hysteresis model or 573 K equilibrium transfer',fitted_coefficients_reused_as_inputs=False,maximum_solver_refinement_difference=max(refined))
    dump(out/'summary.json',summary)
    sourcefiles=[data/x for x in ['parameters.csv','assumptions.csv','huot_observations.csv','external_density_context.csv','retained_b001_context.csv','baseline.json']]
    own_outputs=[out/n for n in ['kinetic_fits.csv','kinetic_residuals.csv','kinetic_raster_stress.csv','derived_phase_properties.csv','reference_PCT.csv','thermo_scenarios.csv','predicted_PCT.csv','PCT_comparison.csv','summary.json']]+[figs/(n+ext) for n in ['01_measured_kinetics','02_reference_fits','03_reference_thermodynamics','04_defect_PCT_predictions','05_defect_energy_sensitivity'] for ext in ['.png','.svg']]
    manifest=dict(scope='C002 C201-C203; thermodynamic part of C205; C204 remains pending F001',created_utc=datetime.now(timezone.utc).isoformat(),code_sha256=sha(Path(__file__)),reused_model_code=dict(path='scripts/stage03_kinetics.py',sha256=sha(run/'scripts/stage03_kinetics.py')),input_files={p.relative_to(run).as_posix():sha(p) for p in sourcefiles},calibration_dataset='H99-U-DES-623 only',kinetic_fit_ids=[r['fit_id'] for r in fits],fitted_parameter_adoption=False,physical_model_status='Elastic PCT scenarios computed; no density-dependent kinetic prediction run',runtime=dict(Python=platform.python_version(),**{n:importlib.metadata.version(n) for n in ['numpy','scipy','matplotlib','reportlab','pypdf']}),output_files={p.relative_to(run).as_posix():sha(p) for p in own_outputs})
    dump(out/'run_manifest.json',manifest)
    print(json.dumps(summary,indent=2))

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--run',type=Path,default=Path(__file__).resolve().parents[1]);main(p.parse_args().run)
