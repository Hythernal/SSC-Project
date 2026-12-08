"""Create the review report from approved inputs and completed C001 results."""
from pathlib import Path
import argparse,csv,json,html,tempfile
from datetime import datetime
from zoneinfo import ZoneInfo
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import numpy as np
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Table,TableStyle,Image,PageBreak,KeepTogether
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib.enums import TA_LEFT,TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont

def read(p):
    with p.open(encoding='utf-8-sig',newline='') as f:return list(csv.DictReader(f))
def norm(s):return str(s).replace('–','-').replace('—','-').replace('\u2011','-')
def make(run):
    final=run/'final';final.mkdir(exist_ok=True);d=run/'01_input_data';ps={r['item_id']:r for r in read(d/'approved/parameters.csv')}
    fixed=read(run/'results/stage03/huot_fixed_time.csv');metrics=read(run/'results/stage03/p26_metrics.csv');fits=read(run/'results/stage03/kinetic_fits.csv');points=read(run/'results/stage03/fit_residuals.csv')
    desc=read(run/'results/stage04/dislocation_descriptors.csv');comps=read(run/'results/stage04/composition_comparison.csv');shared=read(run/'results/stage05/pct_shared_content.csv');hyp=read(run/'results/stage05/hypotheses.csv');src={r['source_id']:r for r in read(d/'sources.csv')}
    observations=read(d/'approved/observations.csv')
    temporary=tempfile.TemporaryDirectory(prefix='ssc-report-figures-');temp=Path(temporary.name);report_images={}
    # Present existing Stage 3 predictions directly; no fitted coefficient is used in a new physical model.
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':9,'axes.spines.top':False,'axes.spines.right':False,'svg.fonttype':'none','svg.hashsalt':'ssc-final-report'})
    fig,axes=plt.subplots(2,2,figsize=(7.1,5.6),layout='constrained')
    styles={'JMAK':('#32256b','-'),'CV3':('#ce7b10','--'),'CVD3':('#008b96',':')}
    for col,ds in enumerate(['P26-F-ABS','P26-G-DES']):
        rr=[r for r in points if r['dataset_id']==ds and r['model']=='JMAK'];x=[float(r['time_s']) for r in rr];y=[float(r['raw_signed_source_wt_percent']) for r in rr]
        axes[0,col].plot(x,y,'o',color='#41474c',ms=3,label='Source')
        for model,(color,line) in styles.items():
            rr=[r for r in points if r['dataset_id']==ds and r['model']==model];t=[float(r['time_s']) for r in rr]
            axes[0,col].plot(t,[float(r['prediction_signed_wt_percent']) for r in rr],line,color=color,lw=1.3,label=model)
            axes[1,col].plot(t,[float(r['residual_signed_wt_percentage_points']) for r in rr],line,color=color,lw=1.1)
        axes[0,col].set(title='FeTiH absorption' if col==0 else 'FeTiH/GO desorption',ylabel='Source H change (wt%)',xlabel='Time (s)')
        axes[1,col].axhline(0,color='#6e7479',lw=.6);axes[1,col].set(xlabel='Time (s)',ylabel='Source minus fit (wt% points)')
        for ax in axes[:,col]:ax.grid(alpha=.18)
    axes[0,0].legend(frameon=False,fontsize=7.7);fig.savefig(run/'figures/stage05/kinetic_diagnostics_report.png',dpi=200,bbox_inches='tight');fig.savefig(run/'figures/stage05/kinetic_diagnostics_report.svg',bbox_inches='tight',metadata={'Date':None});plt.close(fig)
    # Report-sized versions keep axis labels readable at their final printed width.
    plt.rcParams.update({'font.size':9.5})
    fig,axes=plt.subplots(1,2,figsize=(7.1,3.5),layout='constrained')
    for ax,branch,T in zip(axes,['ABS','DES'],[573,623]):
        for code,color,label in [('U','#747b82','Unmilled'),('M20','#245d9a','20 h milled')]:
            rr=sorted([r for r in observations if r['dataset_id']==f'H99-{code}-{branch}-{T}'],key=lambda r:float(r['time_s']))
            x=[float(r['time_s']) for r in rr];y=[float(r['H_content_value']) for r in rr]
            ax.fill_between(x,[float(r['digitization_bound_y_low']) for r in rr],[float(r['digitization_bound_y_high']) for r in rr],color=color,alpha=.13)
            ax.plot(x,y,'o-',color=color,ms=2.8,lw=1.2,label=label)
        ax.set(title=f'{branch} at {T} K',xlabel='Time (s)',ylabel='Source H content/change (wt%)',xticks=[0,1000,2000]);ax.legend(frameon=False,fontsize=8);ax.grid(alpha=.18)
    rel='figures/stage03/huot_reference_comparison.png';path=temp/'huot.png';fig.savefig(path,dpi=200,bbox_inches='tight');plt.close(fig);report_images[rel]=path
    fig,axes=plt.subplots(1,2,figsize=(7.1,3.3),layout='constrained',sharey=True)
    for ax,state,color,title in zip(axes,['AM','DH'],['#24619d','#8a5d3b'],['As milled MgH2','Dehydrided Mg']):
        rr=[r for r in desc if r['state']==state];vals=[float(r['spacing_nm']) for r in rr];x=np.arange(4)
        bars=ax.bar(x,vals,color=color,width=.6);ax.set_xticks(x,['Pure\nmilled','FeTiH','FeTiH/\nrGO','FeTiH/\nGO']);ax.set(title=title,ylim=(0,52),ylabel='Geometric spacing (nm)');ax.grid(axis='y',alpha=.18)
        for b,v in zip(bars,vals):ax.text(b.get_x()+b.get_width()/2,v+1,f'{v:.2f}',ha='center',fontsize=8.5)
    rel='figures/stage04/dislocation_spacing.png';path=temp/'spacing.png';fig.savefig(path,dpi=200,bbox_inches='tight');plt.close(fig);report_images[rel]=path
    fig,axes=plt.subplots(1,2,figsize=(7.1,3.6),layout='constrained',sharey=True)
    for ax,branch in zip(axes,['ABS','DES']):
        for code,color,label in [('U','#747b82','Unmilled'),('M20','#245d9a','20 h milled')]:
            rr=sorted([r for r in observations if r['dataset_id']==f'H99-{code}-PCT-{branch}'],key=lambda r:float(r['H_content_value']))
            x=np.array([float(r['H_content_value']) for r in rr]);y=np.array([float(r['reported_pressure_Pa']) for r in rr])/1e6
            low=np.array([float(r['digitization_bound_y_low']) for r in rr])/1e6;high=np.array([float(r['digitization_bound_y_high']) for r in rr])/1e6
            ax.errorbar(x,y,xerr=[float(r['digitization_bound_x']) for r in rr],yerr=[y-low,high-y],fmt='o-',color=color,ms=2.7,lw=1,elinewidth=.6,label=label)
        ax.set(yscale='log',title='Observed '+branch,xlabel='Source H content (wt%)',ylabel='Reported pressure (MPa)',xticks=[0,2,4,6]);ax.grid(which='both',alpha=.18);ax.legend(frameon=False,fontsize=8)
    rel='figures/stage05/huot_pct_control.png';path=temp/'pct.png';fig.savefig(path,dpi=200,bbox_inches='tight');plt.close(fig);report_images[rel]=path
    font=Path(matplotlib.get_data_path())/'fonts/ttf'
    for name,file in [('Research','DejaVuSans.ttf'),('ResearchBold','DejaVuSans-Bold.ttf'),('ResearchItalic','DejaVuSans-Oblique.ttf')]:pdfmetrics.registerFont(TTFont(name,str(font/file)))
    pdfmetrics.registerFontFamily('Research',normal='Research',bold='ResearchBold',italic='ResearchItalic',boldItalic='ResearchBold')
    styles=getSampleStyleSheet();styles.add(ParagraphStyle(name='ResearchBody',fontName='Research',fontSize=10.3,leading=14.2,spaceAfter=8))
    styles.add(ParagraphStyle(name='ResearchTitle',fontName='ResearchBold',fontSize=22,leading=27,textColor=colors.black,spaceAfter=10))
    styles.add(ParagraphStyle(name='ResearchHeading',fontName='ResearchBold',fontSize=15,leading=19,spaceBefore=3,spaceAfter=10,textColor=colors.black))
    styles.add(ParagraphStyle(name='ResearchSmall',fontName='Research',fontSize=8.4,leading=11.3,spaceAfter=7))
    styles.add(ParagraphStyle(name='ResearchCell',fontName='Research',fontSize=8.7,leading=11.5,spaceAfter=0))
    story=[];md=[]
    def para(text,small=False):
        md.append(norm(text)+'\n');story.append(Paragraph(html.escape(norm(text)),styles['ResearchSmall' if small else 'ResearchBody']))
    def heading(text):md.append('## '+text+'\n');story.append(Paragraph(html.escape(text),styles['ResearchHeading']))
    def page(text):story.append(PageBreak());heading(text)
    def table(headers,rows,widths):
        md.append('| '+' | '.join(headers)+' |\n| '+' | '.join('---' for _ in headers)+' |\n'+'\n'.join('| '+' | '.join(norm(x) for x in row)+' |' for row in rows)+'\n')
        data=[[Paragraph('<b>'+html.escape(norm(v))+'</b>',styles['ResearchCell']) for v in headers]]+[[Paragraph(html.escape(norm(v)),styles['ResearchCell']) for v in row] for row in rows]
        t=Table(data,colWidths=[w*72 for w in widths],repeatRows=1,hAlign='LEFT')
        commands=[('BACKGROUND',(0,0),(-1,0),colors.HexColor('#dce7ef')),('GRID',(0,0),(-1,-1),.45,colors.HexColor('#d9d9d9')),('VALIGN',(0,0),(-1,-1),'MIDDLE'),('LEFTPADDING',(0,0),(-1,-1),6),('RIGHTPADDING',(0,0),(-1,-1),6),('TOPPADDING',(0,0),(-1,-1),6),('BOTTOMPADDING',(0,0),(-1,-1),6)]
        for i in range(1,len(data)):
            if i%2==0:commands.append(('BACKGROUND',(0,i),(-1,i),colors.HexColor('#f5f7f9')))
        t.setStyle(TableStyle(commands));story.extend([t,Spacer(1,9)])
    def image(rel,width,caption):
        p=report_images.get(rel,run/rel);from PIL import Image as PILImage
        im=PILImage.open(p);w,h=im.size;story.append(Image(str(p),width=width*72,height=width*72*h/w));md.append(f'![{caption}](../{rel})\n');para(caption,small=True)
    title='Magnesium hydride milling and dislocation analysis'
    md.append('# '+title+'\n');story.append(Paragraph(title,styles['ResearchTitle']))
    para('Final report for the C001 v1 reduced scope | 12 November 2026')
    heading('Main finding')
    para('The selected measurements support improved finite-time sorption in the ball-milled Huot specimen. They do not identify the fraction of that improvement caused by dislocations. Dislocation density supplies a geometric descriptor, while catalyst chemistry, particle and surface state, phase fractions and cycling remain competing explanations. This is a non-identifiability result for the available evidence, not a claim that dislocations cannot affect hydrogen storage.')
    table(['Result','Finding','Limit'],[
        ['Huot comparison','At 573 K and 1500 s: 7.23 source wt% for milled powder versus 2.70 for unmilled powder.','Nonzero initial content and incomplete unmilled endpoints are preserved.'],
        ['Kinetic fits','JMAK has the lowest original-scale RMSE among the three candidates on all six Paramonov 2026b (P26) curves.','Structured residuals remain; a unique microscopic mechanism is not established.'],
        ['Dislocation descriptors','Eight geometric length descriptors span 8.61 to 44.72 nm.','Hydride and metal states are separate; the descriptor is not a measured H transport distance or D.'],
        ['Observed PCT','Four pressure-composition-temperature (PCT) branches at 623 K and 29 shared-content comparisons are retained.','Unmilled desorption was not equilibrated; no equilibrium shift or enthalpy is identified.']],[1.15,2.95,2.65])
    para('All calculations use the approved C001 input set and its stated limits. C01-C05 are complete within the reduced scope. Quantitative diffusivity, trapping, spatial moving fronts and thermodynamic fitting remain deferred or excluded. The earlier four-defect and nine-state package has not been claimed as complete.')
    para('The latest instruction authorizes continuous execution and a final report. It changes the previous one-stage-per-request cadence and the earlier exclusion of report preparation. Approval requirements for new data, assumptions and downstream physical-model inputs remain in force. The frozen C001 submission is preserved as historical decision evidence.')

    page('Structure and evidence compatibility')
    para('Mg is hexagonally close packed. The common MgH2 structure is tetragonal and rutile type. Hydrogen uptake involves surface adsorption and dissociation, entry into Mg, transport, nucleation and hydride growth; the reverse process includes hydride decomposition and H recombination. Mg + H2 ⇌ MgH2 is the overall atom-balanced reaction. No atomic coordinates, lattice constants or numerical defect populations were adopted. [S06, Chapter 13, printed p. 360 / PDF p. 373]')
    para('Huot labels the common hydride beta, while the 2026 studies use alpha for their common hydride label. The phase mapping follows structural identity rather than the Greek letter alone. A dislocation is a line defect. Its disturbed lattice and surrounding elastic field can affect local H interactions, but a positive rate effect is not imposed here. General metal trapping examples provide qualitative context only; Pd/Nb trap parameters were not transferred to MgH2. [S01, S05, S13]')
    heading('Initial Huot characterization')
    table(['Initial XRD phase','Mass fraction source wt%','Coherent size source nm','RMS microstrain source %'],[
      ['beta MgH2',ps['H99-XRD-BETA-W']['raw_value_or_range'],ps['H99-XRD-BETA-SIZE']['raw_value_or_range'],ps['H99-XRD-BETA-STRAIN']['raw_value_or_range']],
      ['gamma MgH2',ps['H99-XRD-GAMMA-W']['raw_value_or_range'],ps['H99-XRD-GAMMA-SIZE']['raw_value_or_range'],ps['H99-XRD-GAMMA-STRAIN']['raw_value_or_range']],
      ['MgO',ps['H99-XRD-MGO-W']['raw_value_or_range'],ps['H99-XRD-MGO-SIZE']['raw_value_or_range'],'not reported']],[1.2,1.75,1.85,1.95])
    para('Parentheses retain the source convention of three standard deviations in the last reported digits. These are initial XRD estimates, not the later sorption-state phase fractions or an independent dislocation-density measurement. Coherent size is not a powder-particle radius, and RMS microstrain is not signed uniform elastic strain. [S01 Table 1; approved B003]')
    para('The source BET areas are 1.2 and 9.9 m2/g for unmilled and milled states respectively. These separate characterization observations show why a density-only explanation would be underdetermined; they are not in-situ surface areas during each kinetic trace. The source-specific specimen, phase and processing limits remain in the approved records. [S01; approved B002]')
    table(['Evidence set','Role in this report','Compatibility boundary'],[['Huot 1999','Unmilled and milled measurements at matched source temperature','Initial XRD and later sorption states remain distinct.'],['Paramonov 2026b','Densities and sorption for differently catalyzed powders','Same nominal final milling duration; chemistry varies and density is not measured during the trace.'],['Other supplied sources','Thermodynamic, structural and defect context','Sabitu curves and Hamm film-model values are excluded from numerical transfer.']],[1.35,2.4,3.0])

    page('Measured Huot sorption comparison')
    para('C01 retains raw source content and signed release. Values below are interpolated only between approved neighboring samples at the preapproved comparison times. No unmilled endpoint, zero-time point or induction correction was invented. [S01 Figures 3 and 4]')
    table(['Branch and temperature','Time s','Unmilled source wt%','Milled source wt%'],[[r['branch']+' '+r['T_K']+' K',r['time_s'],f"{float(r['U_value_wt_percent']):.2f}",f"{float(r['M20_value_wt_percent']):.2f}"] for r in fixed],[2.15,.8,1.9,1.9])
    image('figures/stage03/huot_reference_comparison.png',6.75,'Figure 1. Approved source comparisons. Shading is the vertical raster extraction envelope, not experimental measurement uncertainty. Connecting segments guide the eye between retained samples.')
    para('The milled trace has greater plotted H content at the selected absorption times and greater release magnitude at the selected desorption times. This is whole-process performance under the reported protocols. The different initial contents and material/cycling states prevent its conversion into an isolated defect response or intrinsic rate coefficient.')
    para('The desorption caption/prose disagreement of 0.015 versus 0.01 MPa remains unresolved. The exact source wt% denominator and absolute/gauge pressure convention are unconfirmed. No active-mass or affinity correction is applied. Full bracketing input IDs, SI source-basis fractions and raster stress ranges are in results/stage03/huot_fixed_time.csv.',small=True)

    page('Finite window timing and model comparison')
    para('C02 fits each P26 branch separately at 573 K. Reported absorption and desorption pressures are 1 MPa and 1 kPa. All three composites have the same nominal 3 h final milling duration, different catalysts and a reported nominal total catalyst content of 30 wt%. Cycle number and exact capacity denominator remain unresolved. [S13 Figure 12 and Table 2]')
    table(['Composition','Branch','Maximum source wt%','t50 s','t90 s'],[[r['composition'],r['branch'],f"{float(r['source_maximum_wt_percent']):.2f}",f"{float(r['t50_s']):.0f}",f"{float(r['t90_s']):.0f}"] for r in metrics],[1.65,.8,1.7,1.1,1.1])
    para('Times use the source clock and interpolation between measured graph samples. Each target is a fraction of the corresponding finite-experiment Table 2 maximum, not an established equilibrium conversion. GO gives the shortest desorption t90 in these data. For absorption, rGO reaches 90% of its lower maximum earlier, while GO has the larger source-reported uptake at 100 s. A normalized timing ranking therefore depends on the amount defined as the target.')
    para('Curve codes use F for FeTiH, R for FeTiH/rGO and G for FeTiH/GO; ABS and DES denote absorption and desorption.',small=True)
    table(['Curve','JMAK K s⁻¹','n','RMSE wt% points','Outside raster envelope'],[[r['dataset_id'].replace('P26-',''),f"{float(r['rate_s_inverse']):.4g}",f"{float(r['n']):.3f}",f"{float(r['RMSE_wt_percentage_points']):.4f}",r['points_outside_combined_raster_envelopes']+'/'+r['sample_count']] for r in fits if r['model']=='JMAK'],[1.25,1.45,.65,1.45,1.55])
    para('JMAK is lowest in unweighted original-scale RMSE on all six curves, with two fitted parameters versus one for CV3 or CVD3. The ranking describes the approved objective and selected samples; it is not a statistical model-selection test. All 18 nominal fits, intervals and coefficients remain in results/stage03/kinetic_fits.csv.')
    para('No fitted coefficient is an atomic diffusivity. Coefficients are retained as results and have not been adopted as inputs to another physical model. Eight observations slightly exceed their tabulated normalization maxima; they remain in the data and residual objective.',small=True)
    para('Functions: JMAK X = 1 - exp[-(Kt)^n]; CV3 1 - (1-X)^(1/3) = kCV t; CVD3 1 - 2X/3 - (1-X)^(2/3) = kCVD t. K, kCV and kCVD are in s⁻¹; n is dimensionless. X uses the declared finite-window capacity normalization.',small=True)

    page('Residuals and uncertainty limits')
    image('figures/stage05/kinetic_diagnostics_report.png',6.75,'Figure 2. Two illustrative source-scale fits and their signed residuals, drawn from the existing Stage 3 predictions. Complete plots and residuals for all six curves are included in the project files. No physical model is inferred from this illustration.')
    para('Every global candidate has mismatches outside some combined raster extraction envelopes, and residuals vary systematically across the traces. No global candidate is accepted as a validated description of the entire microscopic mechanism. Unknown experimental uncertainty prevents a formal statistical rejection test.')
    para('All retained observations are fitted on their original capacity scale over the observed interval. The source maximum is fixed. The source clock is retained, with no fitted induction offset. The JMAK, CV3 and CVD3 forms use positive rate parameters and physically bounded model fractions; observed fractions above one are preserved rather than clipped.')
    para('Raster stress ranges come from eight coherent timing/ordinate perturbations for each nominal fit. They are deterministic extraction sensitivity cases, not experimental confidence intervals or exhaustive error bounds. They exclude unknown measurement, normalization-capacity, induction and model uncertainties. Graphical samples are correlated and are not experimental replicates. Numerical solver refinement changes predictions by less than 0.000001 wt percentage points, which establishes numerical stability for this objective only.')

    page('Dislocation descriptors and attribution')
    para('C04 defines ℓ = 1/√ρ from density estimates obtained by convolutional multiple whole profile (CMWP) X-ray diffraction fitting. With ρ in m⁻², ℓ is in m. This geometric descriptor does not specify a hydrogen travel distance, core connectivity, trapping strength or pipe diffusivity. Source ρ uncertainties are unreported, so spacing uncertainty is not quantified. [S13 Table 4; approved A02]')
    table(['Composition','State and phase','ρ in 10¹⁵ m⁻²','ℓ nm'],[[r['composition'],r['phase'],f"{float(r['rho_m_inverse_squared'])/1e15:g}",f"{float(r['spacing_nm']):.2f}"] for r in desc],[1.6,2.45,1.75,.55])
    image('figures/stage04/dislocation_spacing.png',6.75,'Figure 3. Geometric descriptors are separated by phase. The pure reference here was itself milled; it is not Huot\'s unmilled control. The phase change prevents interpreting the two panels as one-phase defect recovery.')
    para('The rGO composite has the highest as-milled density, whereas GO has the greater reported fixed-time uptake and release. This contradicts an unconditional cross-composition density-only ranking. It does not reject a dislocation contribution under controlled chemistry and matched working state. Source S12 also cautions that overall kinetics does not directly correlate with raw CMWP descriptors in its own material/processing context. Those cohorts are not pooled as independent validation.')

    page('Observed pressure control')
    para('C03 retains all 44 approved PCT samples at 623 K. Source-axis pressure values are reported values; their reference is unconfirmed. Points are compared at 29 existing source-content anchors within paired branch overlap. Interpolation is linear in log pressure between neighboring source points, consistent with the original graph. This is a numerical observation comparison, not an equilibrium model. [S01 Figure 5]')
    image('figures/stage05/huot_pct_control.png',6.75,'Figure 4. Observed branches and raster bounds. Unmilled desorption was explicitly not equilibrated. Connecting points in content order does not reconstruct the pressure/time protocol or per-point hold history.')
    representative=[]
    for branch in ['ABS','DES']:
        rr=[r for r in shared if r['branch']==branch];r=rr[len(rr)//2];representative.append([branch,f"{float(r['source_content_wt_percent']):.2f}",f"{float(r['unmilled_reported_pressure_Pa'])/1e6:.3f}",f"{float(r['milled_reported_pressure_Pa'])/1e6:.3f}"])
    table(['Branch','Existing source content wt%','Unmilled reported MPa','Milled reported MPa'],representative,[.8,2.1,1.95,1.5])
    para('These illustrative matched-content values are nominal interpolations; they are not estimates of an equilibrium pressure change. Three source points share the same low nominal content but different pressures. They are retained without averaging and lie outside the common desorption comparison interval. The incomplete equilibration history, pressure convention and single temperature prevent an enthalpy/entropy fit or a thermodynamic hysteresis claim.')
    para('A change in mobility changes the approach to equilibrium. A true equilibrium-pressure change requires a changed free-energy balance. The present observations do not separate these possibilities quantitatively. Compatible multi-temperature equilibrium data would require an additional approved input set. [S04; C001 deferral]')

    page('Hypothesis assessment and processing proposal')
    short=[['H01','Milling improves finite-time source sorption','Consistent'],['H02','Dislocations uniquely explain the Huot improvement','Not distinguishable'],['H03','Largest as-milled density always gives largest fixed-time source capacity','Inconsistent as a ranking rule'],['H04','One global candidate matches every point within raster bounds','Inconsistent with the recorded extraction bounds'],['H05','The kinetic fit identifies a unique microscopic rate limit','Not distinguishable'],['H06','The PCT establishes a true equilibrium pressure or enthalpy shift','Not distinguishable']]
    table(['ID','Claim tested','Assessment'],short,[.55,4.0,2.2])
    para('The H03 and H04 classifications apply to their explicit descriptive claims. They are not a controlled rejection of dislocation physics or a statistical rejection of a kinetic mechanism. The causal tests remain underdetermined by chemistry, phase, surface and cycling differences. The full evidence and limits for each claim are in results/stage05/hypotheses.csv.')
    heading('Recommended processing direction')
    para('Use the documented milled reference as an evidence-backed performance comparison, rather than optimizing for the largest dislocation density. Prioritize reproducible sorption performance at matched source conditions while tracking particle and surface state, phase fractions and the microstructure present during the working cycle. The current evidence does not select an optimum milling duration, a universal catalyst or an isolated dislocation-response coefficient.')
    para('A further comparison should hold chemistry and activation/cycling history fixed, measure density in the same phase and working state as the sorption data, and include an appropriately characterized reference. A recovery treatment could be useful only if its other effects on size, surface and phase are also measured. No new treatment setting is selected or used in this run; any such study needs a documented input/protocol amendment.')
    para('This recommendation is supported by the measured finite-time improvement and by the failure of the density-only ranking across the catalyzed powders. Its practical benefit is a testable processing strategy. Its present limitation is that the independent contribution of dislocations remains unquantified.')

    page('Material context and output completion')
    table(['Material family','Storage picture','Interpretation for the present project'],[['LaNi5Hx','Hydrogen storage in an intermetallic host, with composition-dependent phase behavior.','Useful qualitative reversibility benchmark; no unmatched numerical performance ranking is made.'],['MgH2','A binary hydride formed through Mg/H transport and phase transformation.','Kinetics, material state and thermodynamic stability must be assessed separately.'],['NaAlH4','A complex alanate with staged decomposition and reformation chemistry.','Catalysis and phase-reaction steps limit direct transfer of MgH2 kinetic parameters.']],[1.05,2.75,2.95])
    para('This benchmark is qualitative and uses the supplied approved context sources. It does not introduce new numerical capacities, temperatures or reaction enthalpies. [S06 Chapter 13; S07 printed pp. 31-32 / PDF pp. 8-9]')
    output_status=[['O1','Complete as narrowed','Cited phase and transport context; no atomic-coordinate reconstruction.'],['O2','Complete as narrowed','Dislocation context; numerical point-defect chemistry excluded.'],['O3','Complete','Approved input package, provenance, compatibility and uncertainty records.'],['O4','Deferred','No compatible calibrated D(T) or density-response relation.'],['O5','Complete as narrowed','One-defect descriptors and non-identifiability assessment.'],['O6','Excluded','No supported MgH2 trap-input set adopted.'],['O7','Excluded','No spatial moving-front solver implemented or claimed verified.'],['O8','Complete with limits','Measured comparisons and descriptive fits; mechanistic mismatches retained.'],['O9','Complete as control','Observed PCT comparison; thermodynamic fitting remains deferred.'],['O10','Complete as narrowed','Hypotheses, processing proposal and qualitative benchmark.']]
    table(['Output','Status','Delivered interpretation'],output_status,[.65,1.65,4.45])
    with (final/'output_status.csv').open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.writer(f);w.writerow(['output_id','status','scope_or_limit']);w.writerows(output_status)
    para('Completion refers to the approved reduced calculation list. Excluded calculations are not mislabeled as performed, and no mass-conservation, analytical-diffusion or coupled-hysteresis verification is claimed for an unimplemented spatial/response model.')

    page('Updated plan and reproducibility')
    para('The approved computational run is complete. The next decision is whether the present evidence-limited conclusion is sufficient, or whether a causal dislocation or thermodynamic claim is required. The following work is proposed only; it has not supplied new inputs to this run.')
    future=[['1','Resolve specimen and measurement conventions','Establish capacity denominator, pressure reference, clock/hold history and exact cycling state.','Before intrinsic cross-source rate or thermodynamic comparison.'],['2','Obtain matched defect and sorption evidence','Hold chemistry/protocol fixed and characterize phase-specific working-state density together with particle/surface information.','Before estimating an independent dislocation effect.'],['3','Obtain equilibrated temperature-series PCT','Document separate branches and equilibration/hold criteria for each processing state.','Before fitting enthalpy/entropy or equilibrium hysteresis.'],['4','Select a compatible transport measurement and model','Specify what diffusivity is measured, its phase/geometry/regime, and independently supported response inputs.','Before introducing D(rho), traps or a moving front.']]
    table(['Step','Proposed work','Evidence required','Decision gate'],future,[.5,1.5,2.8,1.95])
    para('Continue autonomously within approved scope. Pause for approval before using new datasets, numerical assumptions, changed applicability or fitted parameters as later physical-model inputs. New experiments and operating settings have not been authorized by these research suggestions. The full updated plan is in final/updated_plan.md.')
    heading('Verification and reproduction')
    para('The approved baseline contains 231 source records and five analysis definitions/assumptions. Stage 3 retains 18 nominal fits and 144 raster stress fits. The remaining calculations retain eight density/spacing states, four PCT branches and six hypothesis assessments. Numerical checks cover approval hashes, dimensions, source signs, physical fraction bounds, residual reconstruction, solver refinement and independent equation/interpolation checks.')
    para('Run the project validators before material calculations. Pinned calculation dependencies are in results/stage03/requirements.txt. Reproduce Stage 3 with scripts/stage03_kinetics.py and scripts/verify_stage03.py. Reproduce C03/C04 with scripts/remaining_analysis.py and scripts/verify_remaining.py. The report builder reads these results. final/package_manifest.json records package hashes; final/final_audit.json records final checks. All paths are relative to project-run.')
    para('Unknown experimental uncertainty, correlated graphical sampling, capacity normalization and state mismatch remain scientific limits even when numerical tests pass. Parameter stress ranges are not measurement confidence intervals. Fitted coefficients remain results and were not used to create a physical transport law.')

    page('References and evidence locations')
    for sid in ['S01','S02','S03','S04','S05','S06','S07','S12','S13','S14']:
        r=src[sid];text=f"[{sid}] {r['citation']}. {r['title']}. "+(r['doi_url']+' ' if r['doi_url'] else '')+r['relevant_locations']+'.'
        para(text,small=True)
    para('Sources S02 and S03 are retained for context and compatibility limits; their excluded numerical batches were not used as calculation inputs. Source S12 supplies qualitative contrary/limiting evidence, and S14 remains an alternative reviewed source without an adopted numerical dataset. Source S13 cohorts are not silently pooled with S12 as independent validation.',small=True)
    para('The source catalogue, specimen mapping, evidence categories, raw digitization and exact user decision are preserved under 01_input_data. Original proposals and the Excel review retain their submission labels; the approved baseline and decision log define current authorization.',small=True)
    (final/'final_report.md').write_text('\n'.join(md),encoding='utf-8')
    def furniture(canvas,doc):
        canvas.saveState();canvas.setFont('Research',8);canvas.setFillColor(colors.HexColor('#5b6267'));canvas.drawString(40,27,'Mg-MgH2 project | C001 v1 reduced scope | 12 November 2026');canvas.drawRightString(572,27,f'{doc.page}');canvas.restoreState()
    doc=SimpleDocTemplate(str(final/'final_report.pdf'),pagesize=letter,rightMargin=40,leftMargin=40,topMargin=36,bottomMargin=43,title=title,author='SSC project analysis',pageCompression=1)
    doc.build(story,onFirstPage=furniture,onLaterPages=furniture)
    temporary.cleanup()
    print('Built final_report.pdf and final_report.md from approved results.')

if __name__=='__main__':
    p=argparse.ArgumentParser();p.add_argument('--run-root',type=Path,default=Path(__file__).resolve().parent.parent);a=p.parse_args();make(a.run_root)
