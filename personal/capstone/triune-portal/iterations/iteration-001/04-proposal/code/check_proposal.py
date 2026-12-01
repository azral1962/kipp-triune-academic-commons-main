import hashlib, json, re
from pathlib import Path
from urllib.parse import unquote, urlparse
from scripts.research_workflow import Workflow

root=Path.cwd()
workspace=root/'personal/capstone/triune-portal'
base=workspace/'iterations/iteration-001/04-proposal'
checks={}
p=json.loads((base/'evaluation-plan.json').read_text(encoding='utf-8'))
checks['required_plan_fields']=all(p.get(k) for k in ['hypotheses','baselines','metrics','acceptance_criteria','data_sources','procedure','resource_limit','failure_conditions'])
checks['sample_allocation']=p['sample']['target']==2*p['sample']['per_arm']==2*p['allocation']['per_order']==4*p['allocation']['per_arm_per_order']==20
r=p['resource_limit']
checks['resource_total']=r['staff_hours_total']==r['facilitator_hours']+r['rater_count']*r['hours_per_rater']+r['analyst_hours']==30
checks['schedule']=15+90+25==r['scheduled_minutes_each']==130 and sum([10,10,25,15,20,10])==90
checks['scores']=[m['range'][1] for m in p['metrics'][:2]]==[12,16] and all(len(m['dimensions'])*m['dimension_range'][1]==m['range'][1] for m in p['metrics'][:2])
checks['analysis_seed']=p['analysis']['uncertainty']['resamples']==10000 and p['analysis']['uncertainty']['seed']==4101
checks['readiness_honest']=p['readiness']['field_execution_authorized_by_this_document'] is False and p['resource_limit']['funds_or_staff_confirmed'] is False
snapshot=json.loads((base/'evidence/input-hashes.json').read_text(encoding='utf-8'))['files']
checks['six_inputs_unchanged']=len(snapshot)==6 and all(hashlib.sha256((workspace/k).read_bytes()).hexdigest()==v for k,v in snapshot.items())
human=json.loads((workspace/'phases/03-fundamental-study/evidence/human-learning-status.json').read_text(encoding='utf-8'))
checks['human_status_unchanged']=human['status']=='not_started' and human['responses']==[] and human['assessed'] is False and human['evidence_of_human_mastery'] is False
ci=json.loads((base/'evidence/ci-candidates.json').read_text(encoding='utf-8'))
checks['four_candidate_hashes']=len(ci['candidates'])==4 and all(hashlib.sha256((root/x['repository_path']).read_bytes()).hexdigest()==x['sha256'] for x in ci['candidates'])
links=[]
for f in [base/'proposal.qmd',base/'coordination/handoff.md',*sorted((base/'workers').glob('*.md'))]:
    text=f.read_text(encoding='utf-8')
    for link in re.findall(r'\]\(([^)]+)\)',text):
        link=unquote(link.split('#')[0])
        if link and not urlparse(link).scheme:
            links.append({'file':str(f.relative_to(base)), 'target':link, 'exists':(f.parent/link).resolve().exists()})
checks['markdown_local_links']=bool(links) and all(x['exists'] for x in links)
html=(base/'proposal.html').read_text(encoding='utf-8')
html_links=[]
for link in re.findall(r'href="([^"]+)"',html):
    link=unquote(link.split('#')[0])
    if link and not urlparse(link).scheme:
        html_links.append({'target':link,'exists':(base/link).resolve().exists()})
checks['html_local_links']=all(x['exists'] for x in html_links)
checks['no_template_markers']=not any(re.search(r'\[TODO\]|\[TBD\]',f.read_text(encoding='utf-8')) for f in [base/'proposal.qmd',base/'coordination/handoff.md',*sorted((base/'workers').glob('*.md'))])
w=Workflow(str(workspace))
paths=w.task('04','integrate')['outputs']
errors=w.artifact_errors(paths)
checks['standard_outputs']=not errors
results={'checks':checks,'all_pass':all(checks.values()),'artifact_errors':errors,'links':links,'html_links':html_links,'pdf_visual_review':'pending','limitations':['No field data, human approval, instrument validation or effectiveness established.']}
(base/'evidence/integration-checks.json').write_text(json.dumps(results,ensure_ascii=False,indent=2),encoding='utf-8')
print(json.dumps(results,ensure_ascii=False,indent=2))
if not results['all_pass']:raise SystemExit(1)
