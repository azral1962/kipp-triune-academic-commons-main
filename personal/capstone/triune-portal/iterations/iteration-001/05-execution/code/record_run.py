"""Append an actual subprocess run and logs; run_records are machine provenance only."""
import argparse, datetime, hashlib, json, os, platform, subprocess, sys, uuid
from pathlib import Path

BASE=Path(__file__).resolve().parents[1]
WS=BASE.parents[2]

def record(command, label, expected_code=0, artifacts=()):
    started=datetime.datetime.now(datetime.timezone.utc)
    run_id=started.strftime('%Y%m%dT%H%M%S')+'-'+label+'-'+uuid.uuid4().hex[:6]
    folder=BASE/'evidence/coordinator/runs'/run_id
    folder.mkdir(parents=True)
    env=os.environ.copy()
    env['PYTHONIOENCODING']='utf-8'
    env['PYTHONDONTWRITEBYTECODE']='1'
    proc=subprocess.run(command,cwd=Path.cwd(),env=env,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=240)
    (folder/'stdout.log').write_text(proc.stdout,encoding='utf-8')
    (folder/'stderr.log').write_text(proc.stderr,encoding='utf-8')
    environment={'python':sys.version,'executable':sys.executable,'platform':platform.platform(),'cwd':str(Path.cwd()),'external_ai_called':False,'packages':'standard library for tests/analysis; Quarto only if render command'}
    (folder/'environment.json').write_text(json.dumps(environment,indent=2),encoding='utf-8')
    files=[folder/'stdout.log',folder/'stderr.log',folder/'environment.json']+[Path(p) for p in artifacts]
    row={'command':subprocess.list2cmdline(command),'argv':command,'timestamp':started.isoformat(),'finished_at':datetime.datetime.now(datetime.timezone.utc).isoformat(),'exit_code':proc.returncode,'expected_exit_code':expected_code,'expected_exit_matched':proc.returncode==expected_code,'artifacts':[str(p.resolve().relative_to(WS)).replace('\\','/') for p in files if p.is_file()],'data_kind':'synthetic','scope':'preparation/software check; no real participant data','research_hypothesis_tested':False,'sha256':{str(p.resolve().relative_to(WS)).replace('\\','/'):hashlib.sha256(p.read_bytes()).hexdigest() for p in files if p.is_file()}}
    (folder/'run.json').write_text(json.dumps(row,ensure_ascii=False,indent=2),encoding='utf-8')
    log=BASE/'evidence/coordinator/actual-runs.json'
    previous=json.loads(log.read_text(encoding='utf-8')) if log.exists() else {'runs':[]}
    previous['runs'].append(row)
    log.write_text(json.dumps(previous,ensure_ascii=False,indent=2),encoding='utf-8')
    print(json.dumps({'label':label,'exit_code':proc.returncode,'expected':expected_code,'matched':row['expected_exit_matched'],'record':str(folder/'run.json')}))
    if proc.returncode!=expected_code:
        print(proc.stdout[-4000:]);print(proc.stderr[-4000:])
        raise SystemExit(1)
    return row

if __name__=='__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--label',required=True)
    parser.add_argument('--expected-exit',type=int,default=0)
    parser.add_argument('command',nargs=argparse.REMAINDER)
    args=parser.parse_args()
    command=args.command[1:] if args.command[:1]==['--'] else args.command
    if not command:parser.error('command required')
    record(command,args.label,args.expected_exit)
