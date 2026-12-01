import csv,datetime,hashlib,json,os,re,shutil,subprocess
from pathlib import Path
from urllib.parse import unquote,urlparse
from scripts.research_workflow import Workflow

ws=Path('personal/capstone/triune-portal').resolve();b=ws/'iterations/iteration-001/07-decision'
d=json.loads((b/'decision.json').read_text(encoding='utf-8'))
actions=list(csv.DictReader((b/'action-plan.csv').open(encoding='utf-8')))
before=json.loads((b/'evidence/input-hashes.json').read_text(encoding='utf-8'))['files']
checks={
 'decision_investigate':d['decision']=='investigate',
 'next_phase04_explained':d['next_phase']=='04' and '04-feasibility-review' in d['operational_followup'],
 'recommendation_not_applied':d['human_owner_decision_recorded'] is False and d['applied_to_runner'] is False and d['new_iteration_created'] is False and d['formal_phase_complete'] is False,
 'evidence_files_exist':bool(d['evidence']) and all((ws/p).is_file() for p in d['evidence']),
 'six_inputs_unchanged':len(before)==6 and all(hashlib.sha256((ws/p).read_bytes()).hexdigest()==h for p,h in before.items()),
 'five_pending_actions':len(actions)==5 and all(x['status']=='pending' for x in actions),
 'nine_gaps_mapped':{v for x in actions for v in x['gap_ids'].split(';')}=={f'D{i:02}' for i in range(1,10)},
 'human_hypotheses_untested':d['research_hypothesis_tested'] is False
}
files=[b/'decision.md',b/'coordination/plan.md',b/'coordination/handoff.md',*sorted((b/'workers').glob('*.md'))]
missing=[];count=0
for f in files:
 for link in re.findall(r'\]\(([^)]+)\)',f.read_text(encoding='utf-8')):
  link=unquote(link.split('#')[0])
  if link and not urlparse(link).scheme:
   count+=1
   if not (f.parent/link).resolve().is_file():missing.append(link)
checks['local_links_resolve']=not missing
checks['no_unfilled_report_markers']=not any(re.search(r'\[TODO\]|\[TBD\]',f.read_text(encoding='utf-8')) for f in files)
w=Workflow(str(ws))
checks['runner_gate_preserved']=bool(w.ready('07','plan')) and not w.phase_complete('05') and not w.phase_complete('06') and not w.phase_complete('07')
checks['standard_artifacts_valid']=not w.artifact_errors(w.task('07','integrate')['outputs'])
logs=b/'evidence/render';logs.mkdir(parents=True,exist_ok=True)
env=os.environ.copy();env['LOCALAPPDATA']=str(logs/'runtime');env['DENO_DIR']=str(logs/'deno')
cmd=[shutil.which('quarto'),'render','decision.md','--to','html','--output','decision.html']
p=subprocess.run(cmd,cwd=b,env=env,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=240)
(logs/'stdout.log').write_text(p.stdout,encoding='utf-8');(logs/'stderr.log').write_text(p.stderr,encoding='utf-8')
checks['render_exit0']=p.returncode==0
if p.returncode==0:
 html=(b/'decision.html').read_text(encoding='utf-8')
 links=[unquote(x.split('#')[0]) for x in re.findall('href="([^"]+)"',html)]
 checks['html_links_resolve']=all((b/x).resolve().exists() for x in links if x and not urlparse(x).scheme)
out={'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'checks':checks,'all_pass':all(checks.values()),'local_markdown_links':count,'missing_links':missing,'render_command':cmd,'render_exit_code':p.returncode,'runner_problems':w.ready('07','plan'),'scope':'Preliminary decision support only; no field/research test or human decision fabricated.'}
(b/'evidence/integration-checks.json').write_text(json.dumps(out,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(out,ensure_ascii=True))
if not out['all_pass']:raise SystemExit(1)
