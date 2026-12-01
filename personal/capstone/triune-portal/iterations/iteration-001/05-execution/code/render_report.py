import json,os,shutil,subprocess
from pathlib import Path
base=Path(__file__).resolve().parents[1]
logs=base/'evidence/render';logs.mkdir(parents=True,exist_ok=True)
env=os.environ.copy();env['LOCALAPPDATA']=str(logs/'runtime');env['DENO_DIR']=str(logs/'deno')
cmd=[shutil.which('quarto'),'render','execution-report.md','--to','html','--output','execution-report.html']
result=subprocess.run(cmd,cwd=base,env=env,capture_output=True,text=True,encoding='utf-8',errors='replace',timeout=240)
(logs/'stdout.log').write_text(result.stdout,encoding='utf-8');(logs/'stderr.log').write_text(result.stderr,encoding='utf-8')
(logs/'result.json').write_text(json.dumps({'command':cmd,'exit_code':result.returncode,'output':'execution-report.html','scope':'reading copy of preparation report, no experiment or publishing'},indent=2),encoding='utf-8')
print(result.returncode,result.stderr[-800:])
raise SystemExit(result.returncode)
