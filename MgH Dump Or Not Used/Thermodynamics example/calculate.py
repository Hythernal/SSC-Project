"""Reproduce a pressure-based van't Hoff fit from published graphical PCT data.

Source: El-Eskandarany et al., Scientific Reports 6, 37335 (2016), Fig. 4a.
The four pressures are read from the lower (desorption) plateau at about 2 wt%.
No input pressure is generated from the source's fitted van't Hoff equation.
"""
from pathlib import Path
import sys,os,json,csv,itertools,hashlib,argparse
import numpy as np
from PIL import Image,ImageDraw

ROOT=Path(__file__).resolve().parent
sys.path.insert(0,r'C:\Users\Klarenza\Documents\Codex\work\topic7-workflow-20261111\deps')
os.environ['MPLCONFIGDIR']=str(ROOT/'mpl-cache')
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('--output-dir',type=Path,default=ROOT/'deliverables')
OUT=parser.parse_args().output_dir.resolve();OUT.mkdir(parents=True,exist_ok=True)
A=OUT/'assets';A.mkdir(exist_ok=True)
R=8.31446261815324
temperatures_C=np.array([275.,300.,325.,350.])
T=temperatures_C+273.15
# Pixel positions refer to the publisher's full 1575 x 1284 Fig. 4 JPEG.
# y increases downward. The three major log-scale tick centers calibrate pressure.
tick_y=np.array([418.,252.,85.])
tick_log10_mbar=np.array([2.,3.,4.])
reading_y=np.array([269.,215.5,167.,124.5])
x_reading=379.5
reading_halfwidth_px=3.0
cal_m,cal_b=np.polyfit(tick_y,tick_log10_mbar,1)
log10_mbar=cal_m*reading_y+cal_b
p_mbar=10**log10_mbar
p_bar=p_mbar/1000.
X=1000/T
Y=np.log(p_bar)  # p0=1 bar; argument is dimensionless.
m,b=np.polyfit(X,Y,1)
pred=m*X+b
r2=1-np.sum((Y-pred)**2)/np.sum((Y-Y.mean())**2)
H=-1000*R*m # J/mol H2; x was 1000/T, not 1/T.
S=R*b

# Independent +-3 px readout perturbations are a bounded graphical sensitivity,
# not measurement error bars and not a statistical confidence interval.
corners=[]
for delta in itertools.product([-reading_halfwidth_px,reading_halfwidth_px],repeat=4):
    yy=np.log((10**(cal_m*(reading_y+np.array(delta))+cal_b))/1000.)
    mm,bb=np.polyfit(X,yy,1)
    corners.append((-1000*R*mm,R*bb))
corners=np.array(corners)

im=Image.open(ROOT/'source_figure4.jpg').convert('RGB')
assert im.size==(1575,1284),im.size
im.crop((0,0,810,625)).save(A/'original-pct.png')
# Separate audit image. The report's original figure above has no added marks.
audit=im.copy();draw=ImageDraw.Draw(audit)
for TC,yy in zip(temperatures_C,reading_y):
    draw.ellipse((x_reading-6,yy-6,x_reading+6,yy+6),outline='#00bbbb',width=2)
    draw.text((x_reading+12,yy-7),f'{int(TC)} C',fill='#009999')
audit.crop((0,0,810,625)).save(A/'pct-reading-locations.png')

with (OUT/'pct_vant_hoff_data.csv').open('w',newline='',encoding='utf-8') as f:
    writer=csv.writer(f)
    writer.writerow(['T_C','T_K','1000_over_T_K_inv','source_x_px','source_y_px',
                     'P_des_mbar','P_des_bar','ln_P_over_1bar','P_low_readout_bar','P_high_readout_bar'])
    for tc,tk,xx,yy,pm,pb,lnp in zip(temperatures_C,T,X,reading_y,p_mbar,p_bar,Y):
        vals=(10**(cal_m*np.array([yy+reading_halfwidth_px,yy-reading_halfwidth_px])+cal_b))/1000.
        writer.writerow([f'{tc:.0f}',f'{tk:.2f}',f'{xx:.9f}',x_reading,yy,
                         f'{pm:.9f}',f'{pb:.9f}',f'{lnp:.9f}',f'{vals[0]:.9f}',f'{vals[1]:.9f}'])

result={
 'source_doi':'10.1038/srep37335','source_figure':'4a, PDF page 6',
 'source_image_size_px':list(im.size),'source_figure_sha256':hashlib.sha256((ROOT/'source_figure4.jpg').read_bytes()).hexdigest(),
 'branch':'desorption','material_state':'25 h reactive ball milling with Ni balls; Ni-containing MgH2',
 'temperature_selection':'275-350 C matches the four-temperature interval displayed in source Fig. 4d; 250 C is not fitted',
 'capacity_selection':'approximately 2.0 wt% on the lower plateau of each temperature loop',
 'axis_calibration':{'y_px':tick_y.tolist(),'log10_P_mbar':tick_log10_mbar.tolist(),
                     'slope':cal_m,'intercept':cal_b},
 'reading_y_px':reading_y.tolist(),'reading_sensitivity_px':reading_halfwidth_px,
 'pressure_reference_bar':1.,'fugacity_treatment':'pressure approximation, no equation-of-state correction',
 'fit_x':'1000/T, with T in K','fit_y':'ln(P_des/1 bar)','slope':m,'intercept':b,
 'R_J_mol_K':R,'H_des_kJ_mol_H2':H/1000,'S_des_J_mol_H2_K':S,'R_squared':r2,
 'source_reported_H_des_kJ_mol':75.66,
 'difference_from_source_percent':100*(H/1000-75.66)/75.66,
 'bounded_reading_sensitivity':{'H_des_kJ_mol':[corners[:,0].min()/1000,corners[:,0].max()/1000],
                              'S_des_J_mol_K':[corners[:,1].min(),corners[:,1].max()],
                              'interpretation':'16 independent corner perturbations; excludes calibration/experimental/systematic uncertainty'},
}
(OUT/'fit_results.json').write_text(json.dumps(result,indent=2),encoding='utf-8')

plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,
                     'axes.spines.right':False,'axes.labelsize':11,'legend.fontsize':9})
fig,ax=plt.subplots(figsize=(6.9,3.75))
xx=np.linspace(X.min()-.012,X.max()+.012,200)
ax.plot(xx,m*xx+b,color='#245477',lw=1.8,label='Linear fit to PCT readings')
dy=abs(cal_m)*np.log(10)*reading_halfwidth_px
ax.errorbar(X,Y,yerr=dy,fmt='o',color='#111111',ms=5,capsize=3,
            label='PCT readings; bars show +/-3 px sensitivity')
for tc,xxi,yyi in zip(temperatures_C,X,Y):
    offset=(9,-12) if tc==350 else (8,8)
    ax.annotate(f'{int(tc)} C',(xxi,yyi),xytext=offset,textcoords='offset points',fontsize=9)
ax.set(xlabel=r'Inverse temperature $1000/T$ (K$^{-1}$)',
       ylabel=r'$\ln(P_{des}/1\,bar)$',xlim=(1.59,1.855),ylim=(-.48,1.98))
ax.text(.97,.95,f'y = {m:.4f} x + {b:.4f}\n$R^2$ = {r2:.5f}',transform=ax.transAxes,
        ha='right',va='top',fontsize=10)
ax.grid(alpha=.18)
ax.legend(loc='lower left',frameon=False)
fig.tight_layout()
fig.savefig(A/'calculated-vant-hoff.png',dpi=260)
plt.close(fig)

# Physically meaningful invariance and bookkeeping checks.
assert np.all(np.diff(p_bar)>0)
assert np.max(abs(np.polyval([cal_m,cal_b],tick_y)-tick_log10_mbar))<.0021
assert np.max(abs((m*X+b)-(np.polyfit(1/T,Y,1)[0]/T+np.polyfit(1/T,Y,1)[1])))<1e-10
mp,bp=np.polyfit(X,np.log(p_mbar/10000.),1) # MPa numeric pressure, p0=1 MPa.
assert abs(mp-m)<1e-10
assert abs((b-bp)-np.log(10))<1e-10
assert 70<H/1000<85
assert result['bounded_reading_sensitivity']['H_des_kJ_mol'][0]<H/1000<result['bounded_reading_sensitivity']['H_des_kJ_mol'][1]
print(json.dumps(result,indent=2))
