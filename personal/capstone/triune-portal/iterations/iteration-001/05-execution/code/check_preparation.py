"""Check preparation files/provenance only; never approves a human pilot."""
import hashlib,json,re
from pathlib import Path
from urllib.parse import unquote,urlparse

ROOT=Path.cwd()
WS=ROOT/'personal/capstone/triune-portal'
BASE=WS/'iterations/iteration-001/05-execution'

def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()

def main():
    checks={}
    before=json.loads((BASE/'evidence/input-hashes.json').read_text(encoding='utf-8'))['files']
    checks['all_five_inputs_unchanged']=len(before)==5 and all(digest(WS/p)==h for p,h in before.items())
    human=json.loads((WS/'phases/03-fundamental-study/evidence/human-learning-status.json').read_text(encoding='utf-8'))
    checks['human_status_not_started']=human['status']=='not_started' and human['responses']==[] and human['assessed'] is False
    readiness=json.loads((BASE/'coordination/readiness.json').read_text(encoding='utf-8'))
    checks['user_preparation_scope']=readiness['field_ready'] is False and readiness['human_pilot_executed'] is False and readiness['real_participant_count']==0
    checks['prerequisites_not_invented']=all(x['status'] in ['unconfirmed','unavailable_user_report'] and x['evidence'] is None for x in readiness['items'])
    checks['raw_empty']=not any(p.is_file() and p.name!='.gitkeep' for p in (BASE/'data/raw').rglob('*'))
    manifest=json.loads((BASE/'sources/shared/manifest.json').read_text(encoding='utf-8'))
    checks['four_ci_snapshots_match_original']=len(manifest['ci_snapshots'])==4 and all(digest(ROOT/r['original'])==r['sha256']==digest(BASE/r['snapshot']) for r in manifest['ci_snapshots'])
    checks['no_field_release_or_review_claim']=manifest['field_release_frozen'] is False and manifest['human_review_complete'] is False
    shared='\n'.join(p.read_text(encoding='utf-8') for p in (BASE/'sources/shared').glob('*.md'))
    checks['no_test_case_payload_in_practice']=not any(term in shared for term in ['Dossier rekaan','Atlas','Lumen','8,1/7,4','8,3/7,7'])
    import csv
    templates=list((BASE/'data/templates').glob('*.csv'))
    checks['three_header_only_templates']=len(templates)==3 and all(len(list(csv.DictReader(p.read_text(encoding='utf-8').splitlines())))==0 for p in templates)
    valid_fixture=json.loads((BASE/'data/synthetic/coordinator/fixture.json').read_text(encoding='utf-8'))
    checks['fixture_explicitly_synthetic']=valid_fixture['data_kind']=='synthetic' and valid_fixture['research_hypothesis_tested'] is False and all(p['participant_id'].startswith('SYN-') for p in valid_fixture['participants'])
    checks['negative_real_output_absent']=not any(p.exists() for p in [BASE/'evidence/coordinator/forbidden-real.json',BASE/'evidence/theme-04/forbidden-real.json'])
    for name in ['case-A.md','case-B.md']:
        text=(BASE/'sources/theme-06'/name).read_text(encoding='utf-8')
        checks[name+'_fiction_label']='FIKTIF' in text and 'bukan sumber empiris' in text
    checks['separate_participant_rubric']=(BASE/'sources/theme-06/rubric-M2.md').is_file()
    docs=[BASE/'README.md',BASE/'execution-report.md',BASE/'coordination/handoff.md',*sorted((BASE/'workers').glob('*.md')),*sorted((BASE/'sources').rglob('*.md'))]
    missing=[];nlinks=0
    for p in docs:
        if not p.exists():missing.append({'file':str(p.relative_to(BASE)),'target':'file missing'});continue
        for link in re.findall(r'\]\(([^)]+)\)',p.read_text(encoding='utf-8')):
            link=unquote(link.split('#')[0])
            if link and not urlparse(link).scheme:
                nlinks+=1
                if not (p.parent/link).resolve().is_file():missing.append({'file':str(p.relative_to(BASE)),'target':link})
    checks['local_document_links']=not missing
    runs=json.loads((BASE/'run-records.json').read_text(encoding='utf-8'))['runs']
    checks['actual_run_provenance']=bool(runs) and all(r['command'] and r['timestamp'] and type(r['exit_code']) is int and r['artifacts'] and r['data_kind'] in ['synthetic','simulation','real'] and all((WS/f).is_file() for f in r['artifacts']) for r in runs)
    checks['no_hypothesis_claim_in_runs']=all(r['research_hypothesis_tested'] is False for r in runs)
    checks['worker_outputs_exist']=all((BASE/'workers'/name).is_file() for name in ['theme-04.md','theme-06.md'])
    checks['no_unfilled_report_markers']=not any(re.search(r'\[TODO\]|\[TBD\]',p.read_text(encoding='utf-8')) for p in docs if p.is_file())
    out={'checks':checks,'all_pass':all(checks.values()),'local_links_checked':nlinks,'missing_links':missing,'scope':'preparation only; no clinical/legal approval, field validity, timing, benefit or human mastery inferred','render':'HTML reading copy to be recorded separately'}
    dest=BASE/'evidence/integration-checks.json'
    dest.write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps(out,ensure_ascii=False,indent=2))
    return 0 if out['all_pass'] else 1

if __name__=='__main__':raise SystemExit(main())
