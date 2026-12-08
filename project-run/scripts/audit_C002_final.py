"""Package audit for the current C002/F001 reduced predictive report."""
from pathlib import Path
import csv,json,hashlib,re,sys
from datetime import datetime,timezone
from pypdf import PdfReader
RUN=Path(__file__).resolve().parents[1];OUT=RUN/'results/C002_final'
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def read(p):return list(csv.DictReader(p.open(encoding='utf-8-sig',newline='')))
checks={};summary=json.loads((OUT/'summary.json').read_text());m=json.loads((OUT/'run_manifest.json').read_text());fm=json.loads((OUT/'figure_manifest.json').read_text());rm=json.loads((OUT/'report_manifest.json').read_text());review=json.loads((OUT/'render_review.json').read_text());pdf=OUT/'final_report.pdf';pages=PdfReader(pdf).pages;text='\n'.join(p.extract_text() for p in pages)
for name in ['C002','F001']:
    decision=json.loads((RUN/f'01_input_data/{name}/approval_decision.json').read_text());gate=json.loads((RUN/f'01_input_data/{name}/documentation_checks.json').read_text());checks[name+'_approved']=decision['status']=='approved' and gate['status']==name+'_APPROVED_VERIFIED' and all(gate['checks'].values())
checks['numerical_checks_pass']=all(json.loads((RUN/n).read_text())['status']=='PASS' for n in ['results/C002_reference/verification.json','results/C002_final/verification.json'])
checks['result_code_inputs_and_outputs_unchanged']=m['code_sha256']==sha(RUN/'scripts/analyze_C002_final.py') and all(sha(RUN/n)==h for g in ['input_hashes','output_hashes'] for n,h in m[g].items())
checks['figure_code_inputs_and_outputs_unchanged']=fm['code_sha256']==sha(RUN/'scripts/plot_C002_final.py') and all(sha(RUN/n)==h for g in ['input_hashes','figure_hashes'] for n,h in fm[g].items())
checks['report_code_inputs_and_pdf_unchanged']=rm['report_code_sha256']==sha(RUN/'scripts/build_C002_final_report.py') and rm['pdf_sha256']==sha(pdf) and all(sha(RUN/n)==h for n,h in rm['input_hashes'].items())
checks['all_ten_pages_visually_reviewed']=len(pages)==10 and review['pdf_sha256']==sha(pdf) and review['reviewed_pages']==list(range(1,11)) and review['status']=='PASS' and len(review['rendered_page_hashes'])==10
checks['report_core_results_and_limits']=all(s in text for s in ['3240','0/6','2.800','3.890','3.26-6.33','-0.14%','+2.44%','not a statistical rejection','400-1950','not a fully coupled','not distinguishable','Deferred','Excluded'])
checks['no_pending_gate_for_present_scope']=summary['approval_gaps']==[] and summary['new_inputs_or_assumptions_after_F001']==0 and rm['F001_status']=='approved' and rm['kinetic_density_predictions_run']
checks['adopted_fit_ids_exact']=set(m['F001_adopted_input_ids'])=={r['input_id'] for r in read(RUN/'01_input_data/approved/F001_v1/fitted_parameters.csv')} and len(m['F001_adopted_input_ids'])==36
broken=[]
for path in [RUN/'README.md',RUN/'revised_execution_plan.md',RUN/'execution_checklist.md',OUT/'README.md',OUT/'final_report.md',OUT/'final_plan.md']:
    for target in re.findall(r'!?\[[^\]]*\]\(([^)]+)\)',path.read_text(encoding='utf-8-sig')):
        if '://' in target or target.startswith('#'):continue
        dest=(path.parent/target.strip('<>').split('#')[0]).resolve()
        if not dest.exists() and dest!=OUT/'audit.json':broken.append(str(path)+': '+target)
checks['navigation_links_exist']=not broken
result=dict(status='PASS' if all(checks.values()) else 'FAIL',checked_utc=datetime.now(timezone.utc).isoformat(),checks=checks,failed=[k for k,v in checks.items() if not v],broken_links=broken,completed_calculations=['C201','C202','C203','C204','C205','C206'],completion_scope='Approved reduced conditional model; not original four-defect/spatial/hysteresis scope',new_scientific_inputs_after_F001=0,adopted_joint_vectors=36,kinetic_parameter_states=3240,thermodynamic_parameter_states=78,report_pages=10,scientific_claim_limits=summary['data_limitations'],deferred_or_excluded=['Intrinsic D(T)','Trapping','Spatial/front model','New deltaH/deltaS','Quantitative hysteresis','Causal density-rate identification'])
(OUT/'audit.json').write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8');print(json.dumps({'status':result['status'],'checks':len(checks),'failed':result['failed']}));sys.exit(0 if all(checks.values()) else 1)
