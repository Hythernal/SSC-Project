"""Reader report for completed C201-C203 and the F001 fitted-result handoff."""
from pathlib import Path
import csv,json,hashlib
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Image,Table,TableStyle,PageBreak
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.utils import ImageReader
from pypdf import PdfReader
RUN=Path(__file__).resolve().parents[1];OUT=RUN/'results/C002_reference';FIG=RUN/'figures/C002_reference'
def read(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
summary=json.loads((OUT/'summary.json').read_text());ver=json.loads((OUT/'verification.json').read_text());fits=read(OUT/'kinetic_fits.csv');jmak=[r for r in fits if r['model']=='JMAK'];scenarios=read(OUT/'thermo_scenarios.csv');comp=read(OUT/'PCT_comparison.csv');base=next(r for r in scenarios if r['variation']=='main' and float(r['rho_H_m_inverse_squared'])==5e14)
basecomp=[r for r in comp if r['scenario_id']==base['scenario_id'] and float(r['pressure_offset_Pa'])==0]
R=summary['gas_constant_J_per_mol_K'];fr=summary['main_density_pressure_ratio_range'];dg=summary['main_density_free_energy_range_J_per_mol_H2'];allg=summary['all_one_factor_free_energy_range_J_per_mol_H2'];allp=[np.exp(g/(R*623)) for g in allg]
plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'svg.fonttype':'none','svg.hashsalt':'C002-validation'})
f,axs=plt.subplots(1,2,figsize=(10.8,4.2),layout='constrained')
for ax,offset in zip(axs,[0,101325]):
    for key in sorted({r['target_input_id'] for r in basecomp}):
        rs=[r for r in comp if r['variation']=='main' and float(r['pressure_offset_Pa'])==offset and r['target_input_id']==key]
        density={r['scenario_id']:float(r['rho_H_m_inverse_squared'])/1e15 for r in scenarios}
        ax.plot([density[r['scenario_id']] for r in rs],[float(r['log_pressure_residual_observed_minus_predicted']) for r in rs],'o-',ms=3,label=f"Source H={float(rs[0]['source_content_wt_percent']):.3f} wt%")
    ax.axhline(0,color='#777',linewidth=.8);ax.grid(alpha=.18);ax.set(title=f'Pressure offset {offset/1000:g} kPa',xlabel='Hypothetical MgH2 density (10^15 m^-2)',ylabel='ln(observed / predicted pressure)');ax.legend(frameon=False,fontsize=8)
f.savefig(FIG/'06_PCT_comparison_residuals.png',dpi=180,bbox_inches='tight');f.savefig(FIG/'06_PCT_comparison_residuals.svg',bbox_inches='tight',metadata={'Date':None,'Creator':'C002 held-out PCT diagnostic'});plt.close(f)
styles=getSampleStyleSheet()
styles.add(ParagraphStyle(name='BodyC',fontName='Helvetica',fontSize=9.5,leading=13,spaceAfter=7))
styles.add(ParagraphStyle(name='FineC',fontName='Helvetica',fontSize=8,leading=10.5,spaceAfter=6,textColor=colors.HexColor('#4b5d70')))
styles.add(ParagraphStyle(name='HeadC',fontName='Helvetica-Bold',fontSize=12,leading=15,spaceBefore=8,spaceAfter=7,textColor=colors.HexColor('#255b77')))
story=[]
def p(text,style='BodyC'):story.append(Paragraph(text,styles[style]))
def heading(text):p(text,'HeadC')
def image(name):
    path=FIG/(name+'.png');w,h=ImageReader(str(path)).getSize();height=475*h/w;story.append(Image(str(path),width=475,height=height));story.append(Spacer(1,5))
def table(rows,widths):
    cells=[[Paragraph(str(x),styles['FineC']) for x in row] for row in rows]
    t=Table(cells,colWidths=widths,hAlign='LEFT');t.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#e6eef4')),('VALIGN',(0,0),(-1,-1),'TOP'),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),5),('LINEBELOW',(0,0),(-1,0),.6,colors.HexColor('#8298ac')),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.white,colors.HexColor('#f4f7fa')])]))
    story.append(t);story.append(Spacer(1,7))
def page(title):story.append(PageBreak());p(title,'Title')
p('C002 APPROVED CALCULATIONS - 13 NOVEMBER 2026','FineC')
p('Reference sorption and dislocation thermodynamics','Title')
p('Huot is the main experimental comparison. Supporting references supply phase properties and model bounds. This report completes reference kinetics, reference PCT thermodynamics and conditional elastic defect-energy predictions. Density-dependent kinetic prediction is pending F001 approval of the actual fitted coefficients.')
heading('1. Measured kinetics come first')
image('01_measured_kinetics')
p('Huot (1999), Figures 3-4: unmilled and 20 h ball-milled specimens. Curves retain source time, signed release and the unconfirmed source wt% denominator. Shading and horizontal bars are extraction bounds, not experimental confidence intervals. The 573 K and 623 K protocols remain separate.','FineC')
heading('Current quantitative result')
p(f'The main approved density sweep predicts a pressure ratio of <b>{fr[0]:.6f} to {fr[1]:.6f}</b> relative to the reference PCT at 623 K: approximately <b>{100*(fr[0]-1):+.2f}% to {100*(fr[1]-1):+.2f}%</b>. These are new conditional model predictions, not measured Huot defect properties.')
table([['Work','Status'],['C201 reference fits / C202 PCT','Complete, with endpoint/equilibrium-proxy limits'],['C203 elastic defect thermodynamics','Complete: 78 density/one-factor states'],['C204 density-dependent kinetics','Not run: fitted-result adoption awaits F001'],['Hypothesis assessment','Thermodynamic diagnostic available; kinetic prediction comparison remains pending']],[175,300])
page('2. Reference kinetic fits and their limits')
image('02_reference_fits')
p('Only eight unmilled desorption points at 623 K were fitted, over 400-1950 s. Capacity C1=6.7255795 and C2=7.0842 source wt% are approved proxies from unmilled PCT; offsets O0=0 and O1=0.11082668 source wt% are assumptions. They are not measured final/initial inventories. Ball-milled points were withheld.','FineC')
table([['Fit','K (s^-1)','n','RMSE (pp)','Outside raster']]+[[r['fit_id'].replace('F001-JMAK-',''),f"{float(r['K_s_inverse']):.8g}",f"{float(r['n']):.6f}",f"{float(r['RMSE_source_wt_percentage_points']):.6f}",r['points_outside_combined_raster_envelope']+'/8'] for r in jmak],[75,110,90,100,100])
p('JMAK gives substantially smaller and less systematic residuals than CV3 or CVD3 for this reference interval. Across endpoint assumptions, JMAK RMSE is 0.04490-0.08420 percentage points; CV3 is 0.7743-0.8143 and CVD3 is 1.1593-1.1825. The positive-offset JMAK variants each miss one combined raster envelope and are weaker sensitivity cases.')
p('The local log-parameter condition is about 5.1-5.3, with logK/logn correlation about 0.51-0.59. These describe a conditional fit objective, not statistical confidence. Solver refinement changes predictions by less than 5e-9 percentage points. An acceptable curve fit does not identify a diffusion coefficient or prove a dislocation mechanism.')
p('The F001 proposal retains four nominal JMAK vectors and 32 paired raster-stress vectors. No vector has yet been used in a density-dependent kinetic prediction. Much of the milled early-time record precedes the reference calibration interval; any future prediction there must be labelled extrapolation.','FineC')
page('3. Thermodynamics calculated from PCT')
image('03_reference_thermodynamics')
p('Huot Figure 5 supplies four digitized branches at 623 K. Absorption and desorption remain separate. The authors identify incomplete equilibration of unmilled desorption; that branch is shown as observed data, not used as equilibrium calibration.','FineC')
heading('Derived quantity and pressure convention')
p('The relative gas chemical potential is mu_H2,rel = R T ln(f / 100000 Pa), per mole H2. The approved ideal-gas assumption uses f=P_abs. Both pressure interpretations are retained: P_abs=P_reported, and P_abs=P_reported+101325 Pa. The added value is standard atmospheric pressure, not a measured laboratory ambient pressure.')
p('This graph is a relative gas chemical-potential profile along a measured PCT branch. It is not an absolute MgH2 free-energy function. A single temperature cannot determine new enthalpy and entropy values, so no new van\'t Hoff line, deltaH or deltaS is reported.')
heading('Reference used for prediction')
p('Unmilled absorption is a provisional equilibrium proxy under approved assumption C002-A14. The reference is interpolated linearly in log absolute pressure versus retained source H content. Predictions retain this shape and capacity span. There is no content extrapolation, active-mass correction, or conversion of source wt% into an established atomic H/Mg coordinate.')
page('4. New PCT predictions as defect density changes')
image('04_defect_PCT_predictions')
p('All six densities are hypothetical approved inputs. None is labelled as a measured Huot density. Main settings: reference hydride density 5e14 m^-2; metal/hydride density ratio 1; equal edge/screw character; core cutoff b; phase stiffness factors 1. The two panels expose the pressure-convention assumption.','FineC')
table([['Hydride density (m^-2)','delta_g (J/mol H2)','P / P_reference']]+[[f"{float(r['rho_H_m_inverse_squared']):.3g}",f"{float(r['delta_g_form_J_per_mol_H2']):+.3f}",f"{float(r['pressure_ratio_to_reference']):.6f}"] for r in scenarios if r['variation']=='main'],[165,155,155])
p('The relation is f_scenario/f_reference = exp[delta_g_form/(R T)]. The correction subtracts both the Mg reaction-side energy and the reference-state energy. A higher density is not automatically a measured destabilization. Only stored elastic energy is included; missing core chemistry, entropy and defect evolution are excluded by the approved reduced model.','FineC')
page('5. Parameter variation and energy accounting')
image('05_defect_energy_sensitivity')
p('Each line varies one approved parameter group while the other settings remain at their main values. The 78 states comprise 13 one-factor settings at six densities. This is not an exhaustive Cartesian sweep or a statistical uncertainty interval.','FineC')
table([['Phase','G (GPa)','nu','Molar volume (cm3/mol reaction)']]+[[r['phase'],f"{r['G_Pa']/1e9:.5f}",f"{r['nu']:.6f}",f"{r['molar_volume_m3_per_mol_reaction']*1e6:.5f}"] for r in summary['phase_properties']],[110,85,85,195])
p('Mg moduli are derived by Voigt-Reuss-Hill averaging of its approved stiffness tensor; MgH2 uses the reported Hill modulus and Poisson ratio. Molar volumes follow the approved hcp/rutile cells. The fixed-lattice and static-to-hot transfer remain assumptions, with separate +/-20% stiffness stress cases.')
p('For each phase, U=G b^2 rho ln[1/(c_core b sqrt(rho))]/(4 pi kappa), with kappa=1-f_edge nu and U(0)=0 by its limit. The molar formation correction is [V_H U_H - V_Mg U_Mg]_scenario minus the same quantity at the reference densities.')
p(f'The full one-factor set gives delta_g from <b>{allg[0]:+.2f} to {allg[1]:+.2f} J/mol H2</b>, equivalent to pressure changes of <b>{100*(allp[0]-1):+.2f}% to {100*(allp[1]-1):+.2f}%</b> at 623 K. These bounds apply only to the tested scenarios and the stated elastic model.')
page('6. Comparison, hypothesis limits and next decision')
image('06_PCT_comparison_residuals')
p('Only two original milled absorption points lie inside the unmilled reference content domain. The other milled points are still displayed on the PCT graph, but are not used to extrapolate the reference curve. A zero residual would mean nominal agreement. These residuals carry no experimental confidence interval.','FineC')
table([['Source H (wt%)','Unmilled reference (MPa)','Milled observed (MPa)','ln(observed/reference)']]+[[f"{float(r['source_content_wt_percent']):.6f}",f"{float(r['predicted_absolute_pressure_Pa'])/1e6:.6f}",f"{float(r['observed_absolute_pressure_Pa'])/1e6:.6f}",f"{float(r['log_pressure_residual_observed_minus_predicted']):+.6f}"] for r in basecomp],[105,125,125,120])
p('The small, shape-preserving elastic shifts do not reproduce the nominal matched-content branch differences. That is a limitation of this tested prediction family; it does not establish a true equilibrium shift or uniquely reject dislocations. The source reports little absorption-plateau change, while the retained curves differ in shape/content span. Equilibrium-proxy, capacity-basis, extraction and material-state limits remain visible.')
p('F001 now asks to adopt the actual conditional JMAK fits before constructing kinetic density families. Until that decision, there is no prediction-versus-experiment kinetic conclusion. The next calculation will retain the approved signed response ranges and label extrapolation outside 400-1950 s. CV3 and CVD3 are retained as poor descriptive benchmarks, not proposed prediction inputs.')
p(f'Verification: {len(ver["checks"])} numerical/traceability checks passed, including model identities, independent elastic averages, zero/reference limits, pressure positivity and the desorption driving-force direction on the modelled PCT domain. These checks do not validate assumed material inputs.','FineC')
p('Sources: Huot et al. (1999), DOI 10.1016/S0925-8388(99)00474-0; Benyelloul et al. (2015), Revue des Energies Renouvelables 18, 611-631; Zhou et al. (2019), DOI 10.1002/cphc.201800991; Cengeri et al. (2024), DOI 10.1007/s10853-024-09529-0. The kinetic-response scale comes from HPCI report hp240198 and remains an approved assumption for future use. Exact source files, conditions and locations are in the C002 review.','FineC')
def footer(canvas,doc):
    canvas.setFont('Helvetica',8);canvas.setFillColor(colors.HexColor('#536b7c'));canvas.drawString(42,24,'SSC project | C201-C203 results | kinetic density predictions await F001');canvas.drawRightString(553,24,str(doc.page))
pdf=OUT/'reference_and_thermodynamic_report.pdf'
SimpleDocTemplate(str(pdf),pagesize=(595.276,841.89),leftMargin=42,rightMargin=42,topMargin=34,bottomMargin=40,title='Mg-MgH2 reference kinetics and dislocation thermodynamics',author='SSC project').build(story,onFirstPage=footer,onLaterPages=footer)
assert len(PdfReader(pdf).pages)==6
md=f'''# C002 reference and dislocation thermodynamic results

C002 v1 is approved. Completed: C201 reference kinetics, C202 PCT-derived thermodynamics, C203 elastic defect scenarios and the thermodynamic diagnostic part of C205. C204 density-dependent kinetic predictions remain pending F001 approval. This is an interim result report, not a claim that the full predictive project is complete.

## Reference kinetics

![Measured kinetics](../../figures/C002_reference/01_measured_kinetics.png)

![Reference fits](../../figures/C002_reference/02_reference_fits.png)

Four JMAK endpoint/offset fits use only eight unmilled 623 K desorption points over 400-1950 s. K={summary['JMAK_K_range_s_inverse'][0]:.10g} to {summary['JMAK_K_range_s_inverse'][1]:.10g} s^-1; n={summary['JMAK_n_range'][0]:.8g} to {summary['JMAK_n_range'][1]:.8g}. JMAK RMSE is 0.04490-0.08420 source-wt% percentage points. CV3/CVD3 have much larger systematic residuals and are not proposed for adoption. The positive-offset JMAK variants each miss one combined raster envelope. Endpoints remain assumptions; no D or unique mechanism is inferred. [Exact fitted-result proposal](../../01_input_data/F001/review.md).

## Reference PCT thermodynamics

![Reference PCT and relative gas chemical potential](../../figures/C002_reference/03_reference_thermodynamics.png)

Use only the approved ideal-gas relation mu_H2_rel=RT ln(P_abs/100000 Pa), with pressure offsets 0 and 101325 Pa. This is relative gas chemical potential, not an absolute solid free energy. Unmilled absorption is a provisional equilibrium proxy. Unmilled desorption is explicitly not equilibrated. No new deltaH, deltaS, hysteresis solver or 573 K equilibrium transfer is calculated.

## New defect predictions and variations

![Predicted PCT families](../../figures/C002_reference/04_defect_PCT_predictions.png)

![Energy sensitivity](../../figures/C002_reference/05_defect_energy_sensitivity.png)

The main six-density sweep gives delta_g={dg[0]:+.6f} to {dg[1]:+.6f} J/mol H2 and a pressure ratio {fr[0]:.9f} to {fr[1]:.9f} at 623 K ({100*(fr[0]-1):+.3f}% to {100*(fr[1]-1):+.3f}%). The full 78-state one-factor set gives delta_g={allg[0]:+.6f} to {allg[1]:+.6f} J/mol H2 ({100*(allp[0]-1):+.3f}% to {100*(allp[1]-1):+.3f}% pressure change). These are conditional stored-energy predictions; densities are not measured Huot properties. Both MgH2 and Mg contributions and the reference-state correction are included. Static/hot-property, lattice, character, cutoff, entropy and core-energy assumptions retain their C002 limits. One-factor extrema are not exhaustive joint extrema or confidence bounds.

## Experimental comparison and handoff

![Held-out PCT residuals](../../figures/C002_reference/06_PCT_comparison_residuals.png)

Only two original milled absorption points overlap the reference content domain. The tested small shape-preserving shifts do not reproduce their nominal matched-content differences. This is a prediction-family limitation, not proof of equilibrium destabilization or unique defect causality. The source's plateau qualification and the retained curve-shape/content differences remain documented; inputs are not edited to force agreement.

F001 proposes four nominal JMAK vectors plus 32 paired raster-stress vectors (36 total) for conditional kinetic predictions. Any use outside 400-1950 s must be labelled extrapolation. No fitted vector has been used as a downstream kinetic-model input yet.

Verification: {len(ver['checks'])} checks passed. [Verification record](verification.json), [run manifest](run_manifest.json), [all fit values](kinetic_fits.csv), [thermodynamic scenarios](thermo_scenarios.csv), [predicted PCT points](predicted_PCT.csv), [nominal PCT comparison](PCT_comparison.csv). Reproduce with scripts/analyze_C002_reference.py, scripts/verify_C002_reference.py and scripts/build_C002_report.py using the recorded Python versions. The standalone PDF contains the main numerical tables and source notes.
'''
(OUT/'reference_and_thermodynamic_report.md').write_text(md,encoding='utf-8')
(OUT/'report_manifest.json').write_text(json.dumps(dict(pdf_sha256=sha(pdf),report_pages=6,report_code_sha256=sha(Path(__file__)),source_summary_sha256=sha(OUT/'summary.json'),source_verification_sha256=sha(OUT/'verification.json'),extra_figure_hashes={p.name:sha(p) for p in FIG.glob('06_*')},F001_status='pending',kinetic_density_predictions_run=False),indent=2)+'\n',encoding='utf-8')
print(json.dumps(dict(status='REPORT_GENERATED',pages=6,pdf=str(pdf),F001='pending')))
