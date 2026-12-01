import csv,datetime,hashlib,json,os,re,shutil,subprocess,sys
from pathlib import Path
from urllib.parse import urlparse,unquote
from scripts.research_workflow import Workflow

ws=Path('personal/capstone/triune-portal').resolve()
b=ws/'iterations/iteration-001/06-performance'
checks={}
snap=json.loads((b/'evidence/input-hashes.json').read_text(encoding='utf-8'))['files']
checks['prior_five_inputs_unchanged']=all(hashlib.sha256((ws/p).read_bytes()).hexdigest()==h for p,h in snap.items())
rows=list(csv.DictReader((b/'metrics.csv').open(encoding='utf-8')))
human=[r for r in rows if r['data_kind']=='human']
checks['human_values_blank_and_unassessed']=bool(human) and all(r['value']=='' and r['meets_threshold']=='not_assessable' for r in human)
checks['all_metrics_covered']={r['metric'] for r in human}=={'M1','M2','M3','baseline','G1','G2','G3','G4','G5','G6','S1'}
checks['software_counts_sourced']=[int(r['value']) for r in rows if r['data_kind']=='software']==[29,13,19]
gaps=list(csv.DictReader((b/'data-gaps.csv').open(encoding='utf-8')))
checks['nine_explicit_gap_groups']=len(gaps)==9 and all(x['status']=='not_available' for x in gaps)
files=[b/'performance.qmd',b/'coordination/plan.md',b/'coordination/handoff.md',*sorted((b/'workers').glob('*.md'))]
missing=[];n=0
for f in files:
    for link in re.findall(r'\]\(([^)]+)\)',f.read_text(encoding='utf-8')):
        link=unquote(link.split('#')[0])
        if link and not urlparse(link).scheme:
            n+=1
            if not (f.parent/link).resolve().is_file():missing.append({'file':str(f.relative_to(b)),'link':link})
checks['local_links_resolve']=not missing
checks['three_worker_reports']=len(list((b/'workers').glob('*.md')))==3
checks['no_report_template_markers']=not any(re.search(r'\[TODO\]|\[TBD\]',f.read_text(encoding='utf-8')) for f in files)
w=Workflow(str(ws))
checks['phase05_not_marked_complete']=not w.phase_complete('05')
checks['phase06_gate_preserved']=bool(w.ready('06','plan')) and not w.phase_complete('06')
checks['standard_artifacts_valid']=not w.artifact_errors(w.task('06','integrate')['outputs'])
logs=b/'evidence/render';logs.mkdir(parents=True,exist_ok=True)
env=os.environ.copy();env['LOCALAPPDATA']=str(logs/'runtime');env['DENO_DIR']=str(logs/'deno')
cmd=[shutil.which('quarto'),'render','performance.qmd','--to','html','--output','performance.html']
result=subprocess.run(cmd,cwd=b,env=env,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=240)
(logs/'stdout.log').write_text(result.stdout,encoding='utf-8');(logs/'stderr.log').write_text(result.stderr,encoding='utf-8')
checks['html_render_success']=result.returncode==0
if result.returncode==0:
    html=(b/'performance.html').read_text(encoding='utf-8')
    links=[unquote(x.split('#')[0]) for x in re.findall('href="([^"]+)"',html)]
    checks['html_local_links_resolve']=all((b/x).resolve().exists() for x in links if x and not urlparse(x).scheme)
    checks['html_reading_copy_sections']=all(x in html for x in ['Kekurangan data','Diagnosis','Ketidakpastian'])
output={'timestamp_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'checks':checks,'all_pass':all(checks.values()),'local_markdown_links':n,'missing_links':missing,'render_command':cmd,'render_exit_code':result.returncode,'python':sys.version,'scope':'Preliminary reporting audit, no rerun of unchanged pipeline tests or human evaluation.'}
(b/'evidence/integration-checks.json').write_text(json.dumps(output,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(output,ensure_ascii=True,indent=2))
if not output['all_pass']:raise SystemExit(1)
