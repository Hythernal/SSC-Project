"""Validate project documentation and the user-approval boundary; no material model."""
from pathlib import Path
import argparse
import csv
import hashlib
import json
from datetime import datetime
from zoneinfo import ZoneInfo

EVIDENCE = {'measured', 'digitized', 'literature parameter', 'fitted',
            'assumed sensitivity input', 'not available'}
APPROVAL = {'pending', 'approved', 'rejected', 'superseded'}

def read_csv(path):
    with path.open(encoding='utf-8-sig', newline='') as stream:
        reader = csv.DictReader(stream)
        fields = reader.fieldnames or []
        if not fields or len(fields) != len(set(fields)):
            raise ValueError(f'Invalid headers: {path.name}')
        rows = list(reader)
        if any(None in row or any(value is None for value in row.values()) for row in rows):
            raise ValueError(f'Malformed row: {path.name}')
        return fields, rows

def approved_row_errors(row, decisions, proposals, consolidated=None):
    errors = []
    item = row.get('item_id', '')
    key = (row.get('batch_id'), row.get('batch_version'))
    decision = decisions.get(key)
    if consolidated and (not decision or decision.get('approval_status')!='approved'):
        c=consolidated
        proposal=proposals.get((*key,item))
        digest=hashlib.sha256(json.dumps({k:v for k,v in (proposal or {}).items() if k!='approval_status'},sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
        if (c.get('status')=='approved' and c.get('approval_status')=='approved'
                and item in c.get('included_item_ids',[]) and digest==c.get('included_item_hashes',{}).get(item)
                and all(c.get(k) for k in ['decision_on_local','decision_text','approved_scope'])):
            decision=decisions.get(('C001',str(c.get('version'))))
    if row.get('approval_status') != 'approved':
        errors.append(f'{item}: approved table contains an unapproved row')
    if not decision or decision.get('approval_status') != 'approved':
        errors.append(f'{item}: no matching approved batch/version')
    elif not all(decision.get(k) for k in ['decision_text', 'decision_on_local', 'approved_scope']):
        errors.append(f'{item}: approval lacks decision evidence or scope')
    elif item not in decision.get('item_ids', '').split(';'):
        errors.append(f'{item}: outside approved item scope')
    proposed = proposals.get((*key, item))
    if not proposed:
        errors.append(f'{item}: missing exact versioned proposal')
    else:
        # An approval does not authorize edits to a proposal's scientific content.
        for field, value in proposed.items():
            if field != 'approval_status' and row.get(field) != value:
                errors.append(f'{item}: changed approved field {field}')
    if row.get('status') not in EVIDENCE:
        errors.append(f'{item}: invalid evidence category')
    return errors

def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--self-check', action='store_true')
    parser.add_argument('--report')
    parser.add_argument('--require-calculation-approval', action='store_true',
                        help='Fail unless the complete consolidated input package has explicit approval')
    args = parser.parse_args()
    run_root = Path(__file__).resolve().parent.parent
    project_root = run_root.parent
    data = run_root / '01_input_data'
    errors=[]
    tables={}
    for path in data.rglob('*.csv'):
        try:
            tables[path.relative_to(data).as_posix()] = read_csv(path)
        except ValueError as exc:
            errors.append(str(exc))

    register = tables['input_register.csv'][1]
    if [r['input_id'] for r in register] != [f'I{i:02}' for i in range(1,17)]:
        errors.append('Input register must contain I01-I16 exactly once, in order')
    input_ids={r['input_id'] for r in register}
    sources=tables['sources.csv'][1]
    source_ids={r['source_id'] for r in sources}
    if len(source_ids) != len(sources):
        errors.append('Duplicate source IDs')
    for row in sources:
        source = project_root / row['local_relative_path']
        if not source.is_file() or hashlib.sha256(source.read_bytes()).hexdigest() != row['sha256']:
            errors.append(f"Source missing or changed: {row['source_id']}")

    specimens=tables['specimens.csv'][1]
    specimen_ids={r['specimen_id'] for r in specimens}
    if len(specimen_ids) != len(specimens):
        errors.append('Duplicate specimen IDs')
    for row in specimens:
        if row['source_id'] not in source_ids:
            errors.append('Specimen references an unknown source')

    decisions={}
    for row in tables['approval_log.csv'][1]:
        key=(row['batch_id'],row['batch_version'])
        if key in decisions or row['approval_status'] not in APPROVAL:
            errors.append(f'Invalid or duplicate approval key {key}')
        decisions[key]=row
        if row['approval_status']=='pending' and any(row[k] for k in ['decision_text','decision_on_local','approved_scope']):
            errors.append(f'Pending batch has fabricated approval fields: {key}')
        if not (data / row['proposal_path']).is_file():
            errors.append(f'Missing readable batch proposal: {key}')

    proposals={}
    for name, (fields, rows) in tables.items():
        if not name.startswith('proposed/'):
            continue
        for row in rows:
            key=(row['batch_id'],row['batch_version'],row['item_id'])
            if key in proposals:
                errors.append(f'Duplicate proposal item: {key}')
            proposals[key]=row
            if row.get('input_id') and row['input_id'] not in input_ids:
                errors.append(f'Unknown requirement: {key}')
            if row['source_id'] not in source_ids or row['status'] not in EVIDENCE:
                errors.append(f'Unknown source or evidence category: {key}')
            if row['approval_status'] not in APPROVAL:
                errors.append(f'Unknown approval category: {key}')
            if any(s not in specimen_ids for s in row['specimen_id'].split(';')):
                errors.append(f'Unknown specimen: {key}')
            if key[:2] not in decisions or row['item_id'] not in decisions[key[:2]]['item_ids'].split(';'):
                errors.append(f'Proposal item missing from its approval batch: {key}')

    gate_path=data/'consolidated_review.json'
    gate=json.loads(gate_path.read_text(encoding='utf-8')) if gate_path.exists() else {}
    approved_count=0
    for name in ['approved/parameters.csv','approved/observations.csv']:
        seen=set()
        for row in tables[name][1]:
            approved_count+=1
            if row['item_id'] in seen:
                errors.append(f'Duplicate approved item in {name}')
            seen.add(row['item_id'])
            errors.extend(approved_row_errors(row,decisions,proposals,gate))

    self_checks={}
    if args.self_check:
        sample=dict(next(iter(proposals.values())))
        sample['approval_status']='approved'
        key=(sample['batch_id'],sample['batch_version'])
        pending_fixture=dict(decisions[key],approval_status='pending',decision_text='',
                             decision_on_local='',approved_scope='')
        self_checks['reject_pending_batch']=bool(approved_row_errors(sample,{key:pending_fixture},proposals))
        # Synthetic approval is in-memory test data only, never written to any table.
        fixture=dict(decisions[key],approval_status='approved',decision_text='TEST ONLY',
                     decision_on_local='TEST ONLY',approved_scope='TEST ONLY')
        self_checks['accept_matching_test_fixture']=not approved_row_errors(sample,{key:fixture},proposals)
        changed=dict(sample,value_or_range='UNAPPROVED CHANGE')
        self_checks['reject_changed_value']=bool(approved_row_errors(changed,{key:fixture},proposals))
        stale=dict(sample,batch_version='999')
        self_checks['reject_unknown_version']=bool(approved_row_errors(stale,{key:fixture},proposals))
        if not all(self_checks.values()):
            errors.append('Approval-boundary self-check failed')

    gate_path=data/'consolidated_review.json'
    gate=json.loads(gate_path.read_text(encoding='utf-8')) if gate_path.exists() else {}
    # The consolidated decision is tied to exact scientific records and review files.
    if gate.get('ready_for_review'):
        included=gate.get('included_item_ids', [])
        by_id={r['item_id']:r for r in proposals.values()}
        if not included or len(included)!=len(set(included)):
            errors.append('C001 included IDs must be nonempty and unique')
        for item in included:
            row=by_id.get(item)
            if not row:
                errors.append('C001 missing proposed record: '+item)
                continue
            content={k:v for k,v in row.items() if k!='approval_status'}
            digest=hashlib.sha256(json.dumps(content,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode()).hexdigest()
            if digest!=gate.get('included_item_hashes',{}).get(item):
                errors.append('C001 scientific record changed: '+item)
        paths=dict(gate.get('review_file_hashes',{}))
        paths[gate['review_document']]=gate['review_document_sha256']
        for relative,digest in paths.items():
            path=(data/relative).resolve()
            if not path.is_relative_to(data.resolve()) or not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest()!=digest:
                errors.append('C001 review file changed/missing: '+relative)
        coverage=tables.get(gate.get('coverage_table',''),([],[]))[1]
        if [r['calculation_id'] for r in coverage]!=gate.get('proposed_calculations'):
            errors.append('C001 calculation scope does not match coverage table')

    if gate.get('status')=='approved':
        decision=decisions.get(('C001',str(gate.get('version'))),{})
        if decision.get('approval_status')!='approved' or any(decision.get(k)!=gate.get(k) for k in ['decision_on_local','decision_text','approved_scope']):
            errors.append('C001 gate and explicit decision log disagree')
        approved_rows=tables['approved/parameters.csv'][1]+tables['approved/observations.csv'][1]
        if len(approved_rows)!=len(gate['included_item_ids']) or {r['item_id'] for r in approved_rows}!=set(gate['included_item_ids']):
            errors.append('Approved baseline does not match the exact C001 input set')
        assumptions=tables.get('approved/assumptions.csv',([],[]))[1]
        proposed_assumptions={r['assumption_id']:r for r in tables['assumptions.csv'][1]}
        if {r['assumption_id'] for r in assumptions}!=set(gate.get('assumptions',[])) or len(assumptions)!=len(gate.get('assumptions',[])):
            errors.append('Approved assumptions do not match C001')
        for row in assumptions:
            proposal=proposed_assumptions.get(row['assumption_id'],{})
            if row.get('approval_status')!='approved' or not row.get('decision_reference') or any(row.get(k)!=v for k,v in proposal.items() if k not in ['approval_status','decision_reference']):
                errors.append('Approved assumption changed or lacks decision evidence')
        path=(data/gate.get('approved_baseline','')).resolve()
        if not path.is_relative_to(data.resolve()) or not path.is_file() or hashlib.sha256(path.read_bytes()).hexdigest()!=gate.get('approved_baseline_sha256'):
            errors.append('Approved baseline manifest missing or changed')
        else:
            baseline=json.loads(path.read_text(encoding='utf-8'))
            for relative,digest in baseline.get('approved_files',{}).items():
                approved_path=(data/relative).resolve()
                if not approved_path.is_relative_to(data.resolve()) or not approved_path.is_file() or hashlib.sha256(approved_path.read_bytes()).hexdigest()!=digest:
                    errors.append('Approved baseline file missing or changed: '+relative)
        if args.self_check:
            candidate=next(dict(r,approval_status='approved') for r in proposals.values() if r['batch_id']!='B001' and r['item_id'] in gate['included_item_ids'])
            self_checks['accept_exact_consolidated_approval']=not approved_row_errors(candidate,decisions,proposals,gate)
            self_checks['reject_pending_consolidated_approval']=bool(approved_row_errors(candidate,decisions,proposals,dict(gate,status='pending',approval_status='pending')))
            outside=next(dict(r,approval_status='approved') for r in proposals.values() if r['item_id'] not in gate['included_item_ids'])
            self_checks['reject_outside_consolidated_scope']=bool(approved_row_errors(outside,decisions,proposals,gate))
            changed=dict(candidate,value_or_range='UNAPPROVED CHANGE')
            self_checks['reject_changed_consolidated_value']=bool(approved_row_errors(changed,decisions,proposals,gate))
            if not all(self_checks.values()):errors.append('Consolidated approval self-check failed')

    calculation_authorized=bool(not errors and gate.get('status')=='approved' and gate.get('approval_status')=='approved'
                                and gate.get('ready_for_review') is True and gate.get('coverage_complete') is True
                                and gate.get('included_item_ids') and gate.get('proposed_calculations')
                                and all(gate.get(k) for k in ['decision_on_local','decision_text','approved_scope']))
    if args.require_calculation_approval and not calculation_authorized:
        errors.append('Complete consolidated package C001 is not approved; material fitting/simulation is not authorized')

    result=dict(checked_on_local=datetime.now(ZoneInfo('Europe/Warsaw')).isoformat(timespec='seconds'),
                status='PASS' if not errors else 'FAIL',input_groups=len(register),
                inventoried_sources=len(sources),candidate_specimens=len(specimens),
                proposed_items=len(proposals),approved_numerical_records=approved_count,
                numerical_assumptions=len(tables['assumptions.csv'][1]),
                self_checks=self_checks,errors=errors,
                consolidated_review_id=gate.get('review_id'),
                scientific_calculations_authorized=calculation_authorized,
                material_calculations_run=False,
                interpretation='Documentation checks only. No approval decision or scientific validity is inferred.')
    if args.report:
        report=(run_root / args.report).resolve()
        if not report.is_relative_to(run_root):
            raise ValueError('Report must stay within project-run')
        report.parent.mkdir(parents=True,exist_ok=True)
        report.write_text(json.dumps(result,indent=2)+'\n',encoding='utf-8')
    print(json.dumps(result,indent=2))
    raise SystemExit(1 if errors else 0)

if __name__=='__main__':
    main()
