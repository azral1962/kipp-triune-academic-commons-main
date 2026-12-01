import json, os, shutil, subprocess
from pathlib import Path

base = Path(__file__).resolve().parents[1]
logs = base / 'evidence' / 'render'
logs.mkdir(parents=True, exist_ok=True)
env = os.environ.copy()
env['LOCALAPPDATA'] = str(logs / 'runtime')
env['DENO_DIR'] = str(logs / 'deno')
results = []
for fmt, output in [('html','proposal.html'), ('typst','proposal.pdf')]:
    cmd = [shutil.which('quarto'), 'render', 'proposal.qmd', '--to', fmt, '--output', output]
    proc = subprocess.run(cmd, cwd=base, env=env, capture_output=True, text=True, encoding='utf-8', errors='replace', timeout=240)
    (logs / (fmt+'.log')).write_text(proc.stdout+'\n'+proc.stderr, encoding='utf-8')
    results.append({'command':cmd, 'exit_code':proc.returncode, 'output':output})
    if proc.returncode:
        print(proc.stderr[-3000:])
        raise SystemExit(proc.returncode)
(logs / 'results.json').write_text(json.dumps(results,indent=2),encoding='utf-8')
print(json.dumps(results))
