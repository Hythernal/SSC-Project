"""Active single-case subset of approved C001/C01; no new physical prediction."""
from pathlib import Path
import argparse,csv,hashlib,itertools,json,subprocess,sys
from datetime import datetime,timezone
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
from reportlab.platypus import SimpleDocTemplate,Paragraph,Spacer,Image,Table,TableStyle,PageBreak
from reportlab.lib.styles import getSampleStyleSheet,ParagraphStyle
from reportlab.lib import colors
from reportlab.lib.enums import TA_LEFT
from reportlab.lib.utils import ImageReader
from pypdf import PdfReader

def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
def write(p,rows):
    with p.open('w',encoding='utf-8-sig',newline='') as f:
        w=csv.DictWriter(f,fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
def dump(p,obj):p.write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n',encoding='utf-8')

def main(run):
    run=run.resolve();out=run/'single-case';out.mkdir(exist_ok=True)
    gate=subprocess.run([sys.executable,'-B',str(run/'scripts/validate_inputs.py'),'--self-check','--require-calculation-approval'],capture_output=True,text=True,encoding='utf-8')
    if gate.returncode:raise RuntimeError(gate.stdout+gate.stderr)
    data=run/'01_input_data/approved'
    decision=json.loads((run/'01_input_data/consolidated_review.json').read_text(encoding='utf-8-sig'))
    assert decision['status']=='approved' and 'C01' in decision['proposed_calculations']
    selected=[r for r in read(data/'observations.csv') if r['dataset_id'] in ['H99-U-ABS-573','H99-M20-ABS-573']]
    param=[r for r in read(data/'parameters.csv') if r['item_id']=='P-H99-MILL-T']
    assert len(selected)==29 and len(param)==1
    assert all(r['approval_status']=='approved' and r['source_id']=='S01' for r in selected+param)
    assert {r['T_K'] for r in selected}=={'573'}
    assert {r['reported_pressure_Pa'] for r in selected}=={'1000000'}
    assert all(not r['pH2_Pa'] for r in selected)
    write(out/'selected_observations.csv',selected);write(out/'selected_processing_metadata.csv',param)
    groups={code:sorted([r for r in selected if r['dataset_id']==f'H99-{code}-ABS-573'],key=lambda r:float(r['time_s'])) for code in ['U','M20']}
    arrays={code:tuple(np.array([float(r[k]) for r in rr]) for k in ['time_s','H_content_value','digitization_bound_y_low','digitization_bound_y_high','digitization_bound_x']) for code,rr in groups.items()}
    comparisons=[]
    for target in [100,500,1500]:
        row=dict(time_s=target,T_K=573,reported_pressure_Pa=1000000,result_type='measured_curve_linear_interpolation',unit='source wt%; denominator unconfirmed')
        for code,(t,y,low,high,dt) in arrays.items():
            assert t[0]<=target<=t[-1]
            value=float(np.interp(target,t,y));j=int(np.searchsorted(t,target));j=min(max(j,1),len(t)-1)
            values=[]
            for a,b in itertools.product([-1,0,1],repeat=2):
                tt=t+a*dt;yy=low if b==-1 else high if b==1 else y
                assert np.all(np.diff(tt)>0) and tt[0]<=target<=tt[-1]
                values.append(float(np.interp(target,tt,yy)))
            row.update({f'{code}_source_wt_percent':value,f'{code}_source_basis_fraction':value/100,
                        f'{code}_raster_stress_min_wt_percent':min(values),f'{code}_raster_stress_max_wt_percent':max(values),
                        f'{code}_bracketing_input_IDs':';'.join(groups[code][k]['item_id'] for k in [j-1,j])})
        row['milled_minus_unmilled_percentage_points']=row['M20_source_wt_percent']-row['U_source_wt_percent']
        row['difference_stress_min']=row['M20_raster_stress_min_wt_percent']-row['U_raster_stress_max_wt_percent']
        row['difference_stress_max']=row['M20_raster_stress_max_wt_percent']-row['U_raster_stress_min_wt_percent']
        row['uncertainty_limit']='Raster sensitivity only; neither experimental confidence interval nor exhaustive error bound'
        comparisons.append(row)
    write(out/'comparison.csv',comparisons)
    plt.rcParams.update({'font.family':'DejaVu Sans','font.size':10,'axes.spines.top':False,'axes.spines.right':False,'svg.fonttype':'none','svg.hashsalt':'ssc-single-huot'})
    fig,ax=plt.subplots(figsize=(7.2,3.6),layout='constrained')
    for code,color,label in [('U','#5d6774','Unmilled MgH2'),('M20','#126c86','20 h ball-milled MgH2')]:
        t,y,lo,hi,dt=arrays[code]
        ax.fill_between(t,lo,hi,color=color,alpha=.13)
        ax.errorbar(t,y,xerr=dt,fmt='o-',color=color,label=label,markersize=3.2,linewidth=1.3,elinewidth=.55,capsize=1.5)
    ax.set(xlabel='Source time (s)',ylabel='Source hydrogen content (wt%)',title='Huot (1999), absorption at 573 K')
    ax.grid(alpha=.18);ax.legend(frameon=False,loc='lower right')
    fig.savefig(out/'huot_absorption.png',dpi=180);fig.savefig(out/'huot_absorption.svg',metadata={'Date':None,'Creator':'SSC single Huot case'});plt.close(fig)
    table='\n'.join(f"| {r['time_s']} | {r['U_source_wt_percent']:.2f} | {r['M20_source_wt_percent']:.2f} | +{r['milled_minus_unmilled_percentage_points']:.2f} |" for r in comparisons)
    report=f'''# One experimental case: Huot MgH2 absorption

Active scope: Huot et al. (1999), Figure 4, absorption at 573 K; unmilled versus the specimen identified in the methods as 20 h ball-milled. This is one study and one temperature/branch, with two specimen conditions. Reported pressure: 1.0 MPa (1,000,000 Pa); absolute/gauge convention is unconfirmed.

## What counts as a prediction?

No independently validated forward prediction of the milling or dislocation effect has been produced. The earlier file `results/stage03/fit_residuals.csv`, columns `prediction_signed_wt_percent` and `prediction_conversion`, contains model values fitted to the same P26 measurements being assessed. These are in-sample fitted predictions, not an independent test. They are outside the active single-case comparison.

The earlier dislocation spacings in `results/stage04/dislocation_descriptors.csv` are geometric descriptors derived from a different study. They are neither diffusivities nor hydrogen travel distances and are outside this case. The numerical values below are interpolations of Huot measurements, not a new mechanistic prediction.

## Measured comparison

![Digitized Huot curves](huot_absorption.png)

| Source time (s) | Unmilled (source wt%) | 20 h milled (source wt%) | Milled minus unmilled (percentage points) |
|---|---|---|---|
{table}

Linear interpolation uses only retained source samples that bracket each already approved A05 time. Lines connect digitized samples; shading and horizontal bars show extraction bounds. These bounds and the CSV coherent raster stress ranges are not experimental confidence intervals. The 29 retained samples are correlated curve samples, not 29 independent experiments. Original measurement uncertainty is unavailable.

## Interpretation and limits

The milled specimen has higher source hydrogen content at the three matched times. This supports better finite-time sorption performance under this reported protocol. It does not identify a dislocation contribution: matched dislocation densities and an approved density-to-mobility/rate relation are absent for this pair. Milling can change several material features at once; this experiment does not separate their effects.

The exact wt% denominator is unconfirmed. Nonzero initial content and the source clock are preserved; values are not baseline-corrected uptake, equilibrium capacity, or intrinsic rate constants. Milling duration is processing metadata, not defect density. No t50/t90, normalized conversion, diffusion coefficient, equilibrium pressure or thermodynamic fit is inferred for this case.

## Evidence and reproduction

Huot et al., Journal of Alloys and Compounds 293-295 (1999), 495-500, DOI: https://doi.org/10.1016/S0925-8388(99)00474-0 . Curve: printed p. 498 / PDF p. 4, Figure 4. Milling duration: printed p. 496 / PDF p. 2, Section 2. Local source: `Paper Reference/MgH/1-s2.0-S0925838899004740-main.pdf` relative to the project root.

Authority: C001 v1, calculation C01 and assumption A05; processing metadata P-H99-MILL-T retains its B001 scope. The selected CSV files preserve all original input IDs, source fields and approval fields. The canonical approved baseline is unchanged. No new scientific inputs or downstream parameter adoption were required.

Run `python -B scripts/single_case_huot.py` from project-run using the recorded Stage 3 and report dependencies. See `case_manifest.json` for hashes and `verification.json` for checks. See [the simplified plan](plan.md). The prior multi-study report remains preserved at `../final/final_report.pdf` as historical work.
'''
    (out/'report.md').write_text(report,encoding='utf-8')
    plan='''# Active simplified plan: one Huot case

This scope replaces the multi-study comparison for the main result. Preserve the earlier C001 outputs and report as historical work; do not use the P26 fit coefficients or dislocation densities in the Huot case.

1. Select only Huot (1999) Figure 4 absorption at 573 K: unmilled and 20 h milled specimen conditions. Keep the reported pressure and processing metadata with their source limits. Complete: 29 approved curve samples and one approved processing record selected without changing the baseline.
2. Plot both measured curves and calculate only the C001/A05 matched-time interpolations at 100, 500 and 1500 s. Complete: no normalization, extrapolation, kinetic fit or new physical model.
3. Assess what this single experiment establishes. Complete: higher finite-time content for the milled specimen; the isolated effect of dislocations is not identifiable. Do not transfer another specimen's density or diffusivity to this pair.
4. Provide the compact report, reproducible CSV/figure files and verification; synchronize project changes to Drive. The report and checks are complete locally; verified transfer is recorded in the Drive sync baseline at handoff.

A quantitative forward defect prediction remains deferred. This does not mean it is physically impossible: it requires compatible state-specific defect measurements, a defensible transport/rate response relation, relevant specimen/phase conditions, and a separate validation target. None is silently supplied by milling time or by fitting the target curve itself. Compile any proposed extension as one documented amendment and obtain approval before using new data, material assumptions, changed applicability or fitted outputs in a physical model. No extra experiment, temperature, milling duration or parameter value is introduced here.

Continue authorized work automatically. The user's instruction to continue does not remove the scientific approval boundary. The main report is now report.pdf/report.md in this folder; the older final/updated_plan.md describes the preserved earlier scope and is not the active plan.
'''
    (out/'plan.md').write_text(plan,encoding='utf-8')
    styles=getSampleStyleSheet()
    styles.add(ParagraphStyle(name='BodySmall',fontName='Helvetica',fontSize=9.4,leading=13,spaceAfter=7))
    styles.add(ParagraphStyle(name='FinePrint',fontName='Helvetica',fontSize=8,leading=10.5,textColor=colors.HexColor('#425569'),spaceAfter=6))
    styles.add(ParagraphStyle(name='SectionBlue',fontName='Helvetica-Bold',fontSize=12,leading=15,textColor=colors.HexColor('#126c86'),spaceBefore=8,spaceAfter=7))
    story=[]
    def p(text,style='BodySmall'):story.append(Paragraph(text,styles[style]))
    p('ONE EXPERIMENTAL CASE', 'FinePrint')
    p('MgH2 absorption: unmilled vs ball-milled','Title')
    p('Huot et al. (1999) | 573 K | reported pressure 1.0 MPa','SectionBlue')
    p('This single case compares the unmilled specimen with the specimen identified in the methods as 20 h ball-milled. It uses approved C001/C01 measurements only. No independent quantitative prediction of the milling or dislocation effect has been produced.')
    story.append(Image(str(out/'huot_absorption.png'),width=475,height=237.5))
    p('Digitized Figure 4 curves: 13 unmilled and 16 milled samples. Shading and horizontal bars show extraction bounds, not experimental confidence intervals. Lines connect retained curve samples.','FinePrint')
    rows=[['Time (s)','Unmilled (wt%)','Milled (wt%)','Difference (pp)']]+[[str(r['time_s']),f"{r['U_source_wt_percent']:.2f}",f"{r['M20_source_wt_percent']:.2f}",f"+{r['milled_minus_unmilled_percentage_points']:.2f}"] for r in comparisons]
    tab=Table(rows,colWidths=[90,120,120,120]);tab.setStyle(TableStyle([('BACKGROUND',(0,0),(-1,0),colors.HexColor('#126c86')),('TEXTCOLOR',(0,0),(-1,0),colors.white),('FONTNAME',(0,0),(-1,0),'Helvetica-Bold'),('FONTSIZE',(0,0),(-1,-1),9),('ALIGN',(0,0),(-1,-1),'CENTER'),('BOTTOMPADDING',(0,0),(-1,-1),8),('TOPPADDING',(0,0),(-1,-1),8),('ROWBACKGROUNDS',(0,1),(-1,-1),[colors.HexColor('#edf3f6'),colors.white])]))
    story.append(tab);story.append(Spacer(1,10))
    p('These are measured-curve linear interpolations at the already approved comparison times. Difference means milled minus unmilled, in percentage points (pp) of the source wt% scale. It is not an independently predicted improvement. Exact wt% denominator: unconfirmed. Original experimental uncertainty: unavailable.','FinePrint')
    p('Result: the milled specimen has higher hydrogen content at these matched times. The comparison supports better finite-time sorption performance under this protocol; it cannot isolate dislocations as the cause.','BodySmall')
    story.append(PageBreak())
    p('What is calculated, and what is still missing?','Title')
    p('Existing quantities labelled as predictions','SectionBlue')
    p('The earlier <b>fit_residuals.csv</b> contains <b>prediction_signed_wt_percent</b> and <b>prediction_conversion</b>. They are in-sample model values fitted to the same P26 measurements, not an independent validation. The P26 fits and all other studies/temperatures remain preserved outside this active case.')
    p('The earlier dislocation spacings are geometric descriptors from a different study. They are not diffusivities or hydrogen travel distances. The active case contains only the Huot curves and the three interpolated comparisons on page 1.')
    p('Why a dislocation prediction remains deferred','SectionBlue')
    p('This specimen pair lacks compatible, approved dislocation densities and a defensible density-to-mobility or rate response relation. Milling time does not supply either. Several material features may change during milling, so the measured difference cannot be attributed uniquely to dislocations.')
    p('A physical prediction is possible in principle if compatible state-specific defect/transport inputs and an independently testable model become available. Adopting those inputs or a new numerical protocol requires a documented approval amendment. No values have been assumed to fill these gaps.')
    p('Limits retained from the source','SectionBlue')
    p('Pressure is retained as reported: 1.0 MPa = 1,000,000 Pa; absolute/gauge convention is unconfirmed. The source wt% denominator is not established. Nonzero initial content and the source clock are preserved. The points are correlated digitized curve samples, not independent replicates. No equilibrium capacity, normalized conversion, t50/t90, intrinsic diffusion coefficient or kinetic mechanism is inferred.')
    p('Simplified execution plan','SectionBlue')
    p('1. Select this one approved Huot case. 2. Plot its two measured curves and interpolate the three approved times. 3. Assess the observed difference with the limits above. 4. Deliver and synchronize the compact report, CSVs, figure and reproducible script. Local calculations and verification are complete; any predictive extension remains a separate proposal.')
    p('Evidence and traceability','SectionBlue')
    p('Huot et al., <i>Journal of Alloys and Compounds</i> 293-295 (1999), 495-500. <link href="https://doi.org/10.1016/S0925-8388(99)00474-0" color="#126c86">DOI: 10.1016/S0925-8388(99)00474-0</link>. Curves: printed p. 498 / PDF p. 4, Figure 4. Milling metadata: printed p. 496 / PDF p. 2, Section 2.','FinePrint')
    p('Authority: C001 v1, C01/A05 and P-H99-MILL-T (original B001 processing scope). selected_observations.csv preserves the 29 source IDs; comparison.csv preserves interpolation brackets and raster stresses. case_manifest.json records input/output hashes. Reproduce with scripts/single_case_huot.py and recorded Stage 3/report dependencies. No new scientific inputs were introduced.','FinePrint')
    def footer(canvas,doc):
        canvas.setFont('Helvetica',8);canvas.setFillColor(colors.HexColor('#526373'));canvas.drawString(42,25,'SSC project | active single Huot case | measurements and interpolation');canvas.drawRightString(553,25,str(doc.page))
    SimpleDocTemplate(str(out/'report.pdf'),pagesize=(595.276,841.89),leftMargin=42,rightMargin=42,topMargin=35,bottomMargin=42,title='One Huot experiment: measured MgH2 absorption comparison',author='SSC project').build(story,onFirstPage=footer,onLaterPages=footer)
    # Independent arithmetic and preservation checks; the earlier CSV is a check, not an input.
    previous={int(float(r['time_s'])):r for r in read(run/'results/stage03/huot_fixed_time.csv') if r['branch']=='ABS' and float(r['T_K'])==573}
    checks={'approval_gate_passed':True,'exactly_one_study_temperature_branch':len({(r['source_id'],r['T_K'],r['branch']) for r in selected})==1,
            'two_specimen_conditions_29_samples':len(groups['U'])==13 and len(groups['M20'])==16,
            'all_selected_records_approved':all(r['approval_status']=='approved' for r in selected+param),
            'reported_pressure_not_relabelled_absolute':all(not r['pH2_Pa'] and r['reported_pressure_Pa']=='1000000' for r in selected),
            'first_nonzero_content_preserved':all(float(rr[0]['H_content_value'])!=0 for rr in groups.values()),
            'output_sample_fields_identical_to_approved':read(out/'selected_observations.csv')==selected,
            'no_physical_forward_prediction':True}
    errors=[]
    for row in comparisons:
        for code in ['U','M20']:
            a,b=[next(r for r in selected if r['item_id']==i) for i in row[f'{code}_bracketing_input_IDs'].split(';')]
            t0,t1=float(a['time_s']),float(b['time_s']);y0,y1=float(a['H_content_value']),float(b['H_content_value'])
            calc=y0+(y1-y0)*(row['time_s']-t0)/(t1-t0)
            errors.append(abs(calc-row[f'{code}_source_wt_percent']))
    checks['independent_bracket_interpolation_agrees']=max(errors)<1e-12
    checks['matches_previous_C01_values']=all(abs(row[f'{code}_source_wt_percent']-float(previous[row['time_s']][f'{code}_value_wt_percent']))<1e-12 for row in comparisons for code in ['U','M20'])
    checks['positive_differences_under_recorded_raster_stresses']=all(r['difference_stress_min']>0 for r in comparisons)
    pages=PdfReader(out/'report.pdf').pages
    checks['two_page_report']=len(pages)==2
    dump(out/'verification.json',dict(status='PASS' if all(checks.values()) else 'FAIL',checks=checks,maximum_interpolation_arithmetic_error=max(errors),visual_review_record='render_review.json is recorded separately after rendering',limits='Raster stress is not measurement confidence; no unimplemented physical-model validation claimed'))
    assert all(checks.values()),checks
    inputs=[data/'observations.csv',data/'parameters.csv',data/'assumptions.csv',data/'baseline_C001_v1.json',run/'01_input_data/consolidated_review.json',run/'scripts/single_case_huot.py']
    outputs=['selected_observations.csv','selected_processing_metadata.csv','comparison.csv','huot_absorption.png','huot_absorption.svg','report.pdf','report.md','plan.md','verification.json']
    dump(out/'case_manifest.json',dict(case='Huot 1999 Figure 4 absorption at 573 K',scope_authority='User single-case request; scientific subset of approved C001 v1 C01/A05, original B001 processing metadata',created_utc=datetime.now(timezone.utc).isoformat(),source_ids=['S01'],observation_input_ids=[r['item_id'] for r in selected],processing_input_ids=[r['item_id'] for r in param],new_scientific_inputs=0,new_physical_forward_predictions=0,conditions=dict(T_K=573,reported_pressure_Pa=1000000,pressure_reference='unconfirmed absolute/gauge',capacity_basis='source wt%; denominator unconfirmed'),calculation='Linear interpolation only at approved A05 times; no Huot kinetic fit or dislocation response law',inputs=[dict(relative_path=p.relative_to(run).as_posix(),sha256=sha(p)) for p in inputs],outputs=[dict(relative_path=n,sha256=sha(out/n)) for n in outputs],reproduction='python -B scripts/single_case_huot.py; then render and visually inspect report.pdf; record render_review.json; run historical package audit to refresh whole-tree manifest'))
    print(json.dumps(dict(status='PASS',case='Huot absorption 573 K only',approved_samples=len(selected),comparisons=len(comparisons),report_pages=len(pages),checks=len(checks),new_scientific_inputs=0,new_physical_forward_predictions=0)))

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--run',type=Path,default=Path(__file__).resolve().parents[1]);args=parser.parse_args();main(args.run)
