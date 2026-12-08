"""Scientific figures from approved C002/F001 conditional predictions."""
from pathlib import Path
import csv,json,hashlib
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
RUN=Path(__file__).resolve().parents[1];OUT=RUN/'results/C002_final';FIG=RUN/'figures/C002_final';FIG.mkdir(exist_ok=True)
def read(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def curve(t,r):
    k=float(r['K_predicted_s_inverse']);n=float(r['n_dimensionless']);c=float(r['capacity_proxy_source_wt_percent']);y=float(r['initial_release_offset_source_wt_percent'])
    return y+(c-y)*(-np.expm1(-(k*np.asarray(t))**n))
states=read(OUT/'kinetic_states.csv');obs=read(RUN/'01_input_data/approved/C002_v1/huot_observations.csv');env=read(OUT/'validation_envelopes.csv');req=read(OUT/'required_rate_diagnostic.csv')
mainfit='F001-JMAK-C1-O0::nominal';ref=5e14;rho=[0,5e14,1e15,4.5e15,1e16,1.35e16];t=np.linspace(0,1950,1000)
target=sorted([r for r in obs if r['dataset_id']=='H99-M20-DES-623'],key=lambda r:float(r['time_s']))
reference=sorted([r for r in obs if r['dataset_id']=='H99-U-DES-623'],key=lambda r:float(r['time_s']))
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'svg.fonttype':'none','svg.hashsalt':'C002-final'})
def data(ax,rows,color,label,marker):
    x=np.array([float(r['time_s']) for r in rows]);y=-np.array([float(r['H_content_value']) for r in rows]);lo=-np.array([float(r['digitization_bound_y_high']) for r in rows]);hi=-np.array([float(r['digitization_bound_y_low']) for r in rows]);dx=np.array([float(r['digitization_bound_x']) for r in rows])
    ax.errorbar(x,y,xerr=dx,yerr=[y-lo,hi-y],fmt=marker,color=color,ms=4,capsize=2,elinewidth=.8,label=label,zorder=8)
def save(fig,name):
    fig.savefig(FIG/(name+'.png'),dpi=190,bbox_inches='tight');fig.savefig(FIG/(name+'.svg'),bbox_inches='tight',metadata={'Date':None,'Creator':'Approved C002/F001 scientific calculation'});plt.close(fig)
def axes(ax):
    ax.set(xlabel='Time (s)',ylabel='Released H magnitude (source wt%)',xlim=(0,1950),ylim=(0,7.4));ax.grid(alpha=.18);ax.axvspan(0,400,color='#64748b',alpha=.07,zorder=0)
colors=plt.cm.viridis(np.linspace(.05,.92,len(rho)))
f,axs=plt.subplots(1,2,figsize=(11.4,4.7),layout='constrained')
for ax,family,Fs in zip(axs,['Small response: F = 0.9–1.1','Wider stress: F = 0.5–2'],[(.9,1.1),(.5,2)]):
    for density,color in zip(rho,colors):
        rs=[next(r for r in states if r['fitted_input_id']==mainfit and float(r['reference_rho_H_m_inverse_squared'])==ref and float(r['rho_H_m_inverse_squared'])==density and float(r['response_anchor_F'])==F) for F in Fs]
        yy=np.array([curve(t,r) for r in rs]);ax.fill_between(t,yy.min(axis=0),yy.max(axis=0),color=color,alpha=.11)
        for i,r in enumerate(rs):
            m=float(r['rate_multiplier']);valid=(t>=400)&(t<=1950)&(m*t>=400)&(m*t<=1950)
            label=f'{density/1e15:g}' if i==1 else None
            ax.plot(t,np.where(valid,yy[i],np.nan),color=color,lw=1.2,label=label)
            ax.plot(t,np.where(~valid,yy[i],np.nan),color=color,lw=1,ls='--')
    data(ax,reference,'#475569','Unmilled reference','o');data(ax,target,'#d14937','Milled validation','s');axes(ax);ax.set_title(family)
axs[0].legend(title='Density (10¹⁵ m⁻²) / data',frameon=False,fontsize=8,ncols=2,loc='lower right')
f.suptitle('623 K conditional kinetic density families | nominal C1/O0 fit',fontsize=12)
f.supxlabel('Bands: approved signed F range; dashed: source-clock or mapped-clock extrapolation',fontsize=9)
save(f,'07_kinetic_density_families')
f,axs=plt.subplots(1,2,figsize=(11.4,4.5),layout='constrained')
rs=[r for r in states if float(r['reference_rho_H_m_inverse_squared'])==ref and float(r['rho_H_m_inverse_squared'])==rho[-1] and float(r['response_anchor_F'])==2]
yy=np.array([curve(t,r) for r in rs]);axs[0].fill_between(t,yy.min(axis=0),yy.max(axis=0),color='#8cb4cd',alpha=.7,label='36 paired fits at maximum density, F=2')
for fitid,color in zip(sorted({r['fitted_input_id'] for r in rs if r['reference_fit_stress_case']=='nominal'}),['#123d5a','#286d8d','#735b8e','#ba6b66']):
    r=next(r for r in rs if r['fitted_input_id']==fitid);v=curve(t,r);valid=(t>=400)&(2*t>=400)&(2*t<=1950)
    axs[0].plot(t,np.where(valid,v,np.nan),c=color,lw=1,label=fitid.split('::')[0].replace('F001-JMAK-',''));axs[0].plot(t,np.where(~valid,v,np.nan),c=color,lw=1,ls='--')
data(axs[0],target,'#d14937','Milled validation','s');axes(axs[0]);axs[0].set_title('Endpoint / offset / raster-fit sensitivity');axs[0].legend(frameon=False,fontsize=8,loc='lower right')
for rr,color in zip([0,5e14,4.5e15],['#467c9b','#c27634','#3b8c69']):
    for F,ls in [(.5,'--'),(2,'-')]:
        axs[1].plot(np.array(rho)/1e15,[F**((x-rr)/(rho[-1]-rr)) for x in rho],color=color,ls=ls,marker='o',ms=3,label=f'ref {rr/1e15:g}, F={F:g}')
axs[1].axhline(1,c='#777',lw=.8);axs[1].set(xlabel='Hypothetical MgH₂ density (10¹⁵ m⁻²)',ylabel='Apparent rate multiplier K / Kref',title='Reference-density sensitivity');axs[1].grid(alpha=.18);axs[1].legend(title='Reference density (10¹⁵ m⁻²)',frameon=False,fontsize=8)
f.supxlabel('Paired-vector envelopes are sensitivity ranges, not confidence intervals; dashed kinetic curves extrapolate',fontsize=9)
save(f,'08_kinetic_parameter_sensitivity')
f,axs=plt.subplots(1,2,figsize=(11.4,4.6),layout='constrained')
for family,color in [('wide','#b8d2e1'),('small','#3d7d9d')]:
    es=sorted([r for r in env if r['response_family']==family and float(r['reference_rho_H_m_inverse_squared'])==ref],key=lambda r:float(r['source_time_s']))
    axs[0].fill_between([float(r['source_time_s']) for r in es],[float(r['predicted_release_min']) for r in es],[float(r['predicted_release_max']) for r in es],color=color,alpha=.8,label=family+' joint sensitivity')
data(axs[0],target,'#d14937','Milled observations','s');axs[0].set(xlabel='Time (s)',ylabel='Released H magnitude (source wt%)',title='All approved paired fits and density states',ylim=(0,7.4));axs[0].legend(frameon=False,fontsize=8);axs[0].grid(alpha=.18)
times=sorted({float(r['time_s']) for r in req});low=[];high=[]
for tt in times:
    rs=[r for r in req if float(r['time_s'])==tt];low.append(min(float(r['required_raster_min']) for r in rs));high.append(max(float(r['required_raster_max']) for r in rs))
axs[1].fill_between(times,low,high,color='#f0bfad',alpha=.65,label='Joint fit / target raster range')
for fitid in sorted({r['fitted_input_id'] for r in req if r['fitted_input_id'].endswith('::nominal')}):
    rs=sorted([r for r in req if r['fitted_input_id']==fitid],key=lambda r:float(r['time_s']));axs[1].plot(times,[float(r['required_apparent_multiplier']) for r in rs],lw=1,marker='o',ms=3)
axs[1].axhspan(.5,2,color='#b8d2e1',alpha=.6,label='Approved wider response');axs[1].axhspan(.9,1.1,color='#3d7d9d',alpha=.8,label='Approved small response');axs[1].set(xlabel='Time (s)',ylabel='Required apparent K / Kref',title='Inverse diagnostic only; no model retuning',ylim=(0,max(high)*1.07));axs[1].legend(frameon=False,fontsize=8);axs[1].grid(alpha=.18)
f.supxlabel('Huot 623 K desorption; 100–300 s precedes reference calibration. Raster ranges are not measurement error bars.',fontsize=9)
save(f,'09_validation_and_required_response')
(OUT/'figure_manifest.json').write_text(json.dumps(dict(code_sha256=sha(Path(__file__)),input_hashes={p.relative_to(RUN).as_posix():sha(p) for p in [OUT/'kinetic_states.csv',OUT/'validation_envelopes.csv',OUT/'required_rate_diagnostic.csv',RUN/'01_input_data/approved/C002_v1/huot_observations.csv']},figure_hashes={p.relative_to(RUN).as_posix():sha(p) for p in sorted(FIG.glob('*'))}),indent=2)+'\n')
print(json.dumps({'figures':6,'status':'GENERATED'}))
