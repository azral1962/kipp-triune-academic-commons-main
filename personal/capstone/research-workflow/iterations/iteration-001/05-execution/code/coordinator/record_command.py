"""Record an actual local command without treating synthetic checks as field evidence."""
import argparse
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import platform
import os
import subprocess
import sys
import time
from types import SimpleNamespace
import uuid

PHASE = Path(__file__).resolve().parents[2]
WORKSPACE = PHASE.parents[2]
REPOSITORY = WORKSPACE.parents[2]


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--label', required=True)
    parser.add_argument('--expect-exit', type=int, default=0)
    parser.add_argument('--artifact', action='append', default=[],
                        help='Existing output path relative to workflow workspace')
    parser.add_argument('command', nargs=argparse.REMAINDER)
    args = parser.parse_args()
    command = args.command[1:] if args.command[:1] == ['--'] else args.command
    if not command:
        parser.error('Supply the actual argv after --')
    if not all(c.isalnum() or c in '-_' for c in args.label):
        parser.error('Use a simple alphanumeric run label')
    for name in args.artifact:
        if not (WORKSPACE / name).resolve().is_relative_to(PHASE):
            parser.error('Declared outputs must stay inside this phase')
    key = datetime.now(timezone.utc).strftime('%Y%m%dT%H%M%S') + '-' + args.label + '-' + uuid.uuid4().hex[:6]
    folder = PHASE / 'evidence' / 'coordinator' / key
    folder.mkdir(parents=True)
    env = os.environ.copy()
    env['PYTHONUTF8'] = '1'
    start = datetime.now(timezone.utc).isoformat()
    tick = time.perf_counter()
    with (folder / 'stdout.log').open('w', encoding='utf-8') as out, (folder / 'stderr.log').open('w', encoding='utf-8') as err:
        try:
            result = subprocess.run(command, cwd=REPOSITORY, env=env,
                                    stdout=out, stderr=err, shell=False, timeout=240)
        except subprocess.TimeoutExpired:
            err.write('Command exceeded the 240-second software-check limit.\n')
            result = SimpleNamespace(returncode=124)
        except OSError as exc:
            err.write(str(exc) + '\n')
            result = SimpleNamespace(returncode=127)
    artifacts = [folder / 'stdout.log', folder / 'stderr.log']
    missing = []
    for name in args.artifact:
        path = (WORKSPACE / name).resolve()
        if path.is_file():
            artifacts.append(path)
        else:
            missing.append(name)
    record = {
        'label': args.label, 'command': subprocess.list2cmdline(command),
        'argv': command, 'cwd': str(REPOSITORY), 'timestamp': start,
        'completed_at': datetime.now(timezone.utc).isoformat(),
        'elapsed_seconds': round(time.perf_counter() - tick, 6),
        'exit_code': result.returncode, 'expected_exit_code': args.expect_exit,
        'expectation_met': result.returncode == args.expect_exit and not missing,
        'data_kind': 'synthetic',
        'purpose': 'software checks only; no human observations or efficacy assessment',
        'artifacts': [p.relative_to(WORKSPACE).as_posix() for p in artifacts],
        'artifact_hashes': {p.relative_to(WORKSPACE).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in artifacts},
        'missing_declared_artifacts': missing,
        'environment': {'python': sys.version, 'executable': sys.executable,
                        'platform': platform.platform()},
    }
    (folder / 'record.json').write_text(json.dumps(record, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps({'record': str(folder / 'record.json'),
                      'actual_exit': result.returncode, 'expectation_met': record['expectation_met']}, indent=2))
    return 0 if record['expectation_met'] else 1


if __name__ == '__main__':
    raise SystemExit(main())
