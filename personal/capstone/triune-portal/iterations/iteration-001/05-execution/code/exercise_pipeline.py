"""Independent coordinator rerun and CLI rejection checks; fictional input only."""
import copy, hashlib, importlib.util, json, sys
from pathlib import Path
from record_run import record

BASE=Path(__file__).resolve().parents[1]
pipeline=BASE/'code/theme-04/pilot_pipeline.py'
data=BASE/'data/synthetic/coordinator'
out=BASE/'evidence/coordinator'
data.mkdir(parents=True,exist_ok=True);out.mkdir(parents=True,exist_ok=True)
fixture=data/'fixture.json'
summary=out/'synthetic-summary.json'
record([sys.executable,'-m','unittest','discover','-s',str(pipeline.parent),'-p','test_pilot_pipeline.py','-v'],'unit-tests')
record([sys.executable,str(pipeline),'fixture','--output',str(fixture)],'fixture',artifacts=[fixture])
before=hashlib.sha256(fixture.read_bytes()).hexdigest()
record([sys.executable,str(pipeline),'validate','--input',str(fixture)],'validate')
record([sys.executable,str(pipeline),'analyze','--input',str(fixture),'--output',str(summary)],'analyze',artifacts=[summary])
record([sys.executable,str(pipeline),'analyze','--input',str(fixture),'--mode','real','--output',str(out/'forbidden-real.json')],'reject-real',2)
assert not (out/'forbidden-real.json').exists()
original=json.loads(fixture.read_text(encoding='utf-8'))
for label in ['mixed-data','denominator-no-permission','score-on-missing']:
    bad=copy.deepcopy(original)
    if label=='mixed-data':bad['responses'][0]['data_kind']='real'
    elif label=='denominator-no-permission':bad['randomized_aggregate_permitted']=False
    else:
        r=next(x for x in bad['responses'] if x['status']=='missing')
        r['adjudicated_scores']=[0,0,0,0]
    f=data/(label+'.json');f.write_text(json.dumps(bad,indent=2),encoding='utf-8')
    record([sys.executable,str(pipeline),'validate','--input',str(f)],'reject-'+label,2,artifacts=[f])
assert before==hashlib.sha256(fixture.read_bytes()).hexdigest()
r=json.loads(summary.read_text(encoding='utf-8'))
assert r['data_kind']=='synthetic' and r['research_hypothesis_tested'] is False
assert r['primary_observed_assigned_arm_contrast']==3
assert r['bootstrap']['interval']==[1,5]
assert r['burden_diagnostic']['gate']=='fail'
assert len(original['participants'])==4 and len(original['responses'])==12
result={'data_kind':'synthetic','research_hypothesis_tested':False,'unit_test_run':'see recorded unittest log; expected29tests','fixture_people':4,'response_manifest_rows':12,'known_contrast_check':True,'known_bootstrap_interval_check':True,'burden_missing_not_pass_check':True,'input_sha256_unchanged':before,'real_output_absent':True,'adverse_cli_refusals':['mixed-data','denominator-no-permission','score-on-missing'],'warning':'All fixture values invented; not empirical effect estimates or human gate results.'}
(out/'rerun-checks.json').write_text(json.dumps(result,indent=2),encoding='utf-8')
print(json.dumps(result))
