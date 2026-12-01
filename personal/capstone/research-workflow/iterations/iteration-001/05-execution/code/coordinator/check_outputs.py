"""Independent checks for the recorded synthetic demonstration, not pilot efficacy."""
import csv
import hashlib
import json
from pathlib import Path

PHASE = Path(__file__).resolve().parents[2]


def read(name):
    return json.loads((PHASE / name).read_text(encoding='utf-8'))


def main():
    before = read('data/processed/coordinator-synthetic-summary.json')
    final = read('data/processed/coordinator-synthetic-summary-v2.json')
    assert [row['verified_action_proportion'] for row in final['participants']] == [1, .25, .5, .25]
    assert final['delta_verified_action_proportion'] == .25
    assert final['delta_percentage_points'] == 25
    assert final['retained_unknown_status_delta_bounds'] == [0, .5]
    assert final['bootstrap'] == before['bootstrap']
    assert final['bootstrap']['resamples'] == 10000
    assert final['empirical_effect_assessed'] is False
    assert final['field_feasibility']['assessed'] is False
    code_hash = hashlib.sha256((PHASE / 'code/theme-04/pilot_pipeline.py').read_bytes()).hexdigest()
    assert final['provenance']['code_sha256'] == code_hash
    for rel, expected in read('evidence/coordinator/raw-before-checks.json').items():
        assert hashlib.sha256((PHASE / rel).read_bytes()).hexdigest() == expected
    forms = sorted((PHASE / 'sources/theme-06/forms').glob('*.csv'))
    assert len(forms) == 11
    for path in forms:
        with path.open(encoding='utf-8-sig', newline='') as stream:
            rows = list(csv.reader(stream))
        assert len(rows) == 1 and rows[0], path
    report = {
        'status': 'pass', 'data_kind': 'synthetic',
        'empirical_effect_assessed': False,
        'checks': [
            'Independent fictional-case oracle: proportions1,.25,.5,.25; contrast.25=25pp; unknown-status bounds[0,.5]. Test values only.',
            'Participant bootstrap10000 reproducible; final summary provenance matches frozen code.',
            'Original synthetic fixture and artifact hashes unchanged after all checks.',
            'All11 manual CSV forms contain only headers and no participant rows.'
        ]
    }
    (PHASE / 'evidence/coordinator/output-checks.json').write_text(json.dumps(report, indent=2), encoding='utf-8')
    print(json.dumps(report, indent=2))


if __name__ == '__main__':
    main()
