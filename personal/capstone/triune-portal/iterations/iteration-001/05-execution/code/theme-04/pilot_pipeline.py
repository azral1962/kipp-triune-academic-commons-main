"""Triune Portal software preparation only. Standard library; no field execution."""
from __future__ import annotations
import argparse
from collections import Counter
from datetime import datetime, timedelta, timezone
import hashlib
import json
import math
from pathlib import Path
import random
import statistics
import sys

PHASE = Path(__file__).resolve().parents[2]
PROTOCOL = PHASE.parent / '04-proposal/evaluation-plan.json'
ARMS = ('A4', 'B3')
TYPES = ('baseline', 'paper', 'delayed')
STATUSES = {'received', 'missing', 'unscorable', 'aided', 'out_of_window'}


def read(path):
    return json.loads(Path(path).read_text(encoding='utf-8-sig'))


def digest(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def write_new(path, value):
    path = Path(path)
    if path.exists():
        raise ValueError('output exists; choose a new versioned path')
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2)+'\n', encoding='utf-8')


def instant(value):
    t = datetime.fromisoformat(value.replace('Z', '+00:00'))
    if t.tzinfo is None:
        raise ValueError('timestamp must include timezone')
    return t


def finite_number(value):
    return type(value) in (int, float) and math.isfinite(value) and value >= 0


def vector(value, maximum):
    return isinstance(value, list) and len(value) == 4 and all(type(v) is int and 0 <= v <= maximum for v in value)


def validate_dataset(data, protocol, mode='synthetic'):
    try:
        return _validate(data, protocol, mode)
    except (TypeError, AttributeError, KeyError, IndexError, ValueError) as exc:
        return {'valid': False, 'errors': ['malformed schema: '+str(exc)], 'warnings': []}


def _validate(data, protocol, mode):
    errors, warnings = [], []
    if mode != 'synthetic':
        errors.append('real execution refused: software-only scope; field authorization/prerequisites not verified')
    if protocol.get('project') != 'triune-portal':
        errors.append('wrong project protocol')
    opts = protocol.get('analysis', {}).get('uncertainty', {})
    if (opts.get('resamples'), opts.get('seed')) != (10000, 4101):
        errors.append('unsupported frozen bootstrap parameters')
    metrics = {m['id']: m for m in protocol.get('metrics', [])}
    if metrics.get('M1', {}).get('range') != [0, 12] or metrics.get('M2', {}).get('range') != [0, 16]:
        errors.append('unsupported metric ranges')
    if not isinstance(data, dict):
        raise ValueError('dataset must be object')
    if data.get('schema_version') != 1 or data.get('project') != 'triune-portal':
        errors.append('wrong schema_version/project')
    if data.get('data_kind') != 'synthetic' or data.get('research_hypothesis_tested') is not False:
        errors.append('only explicitly synthetic, nonresearch fixtures accepted')
    if not isinstance(data.get('provenance'), dict) or not data['provenance'].get('purpose'):
        errors.append('explicit provenance purpose required')
    people, responses = data.get('participants'), data.get('responses')
    if not isinstance(people, list) or not isinstance(responses, list):
        raise ValueError('participants and responses must be arrays')
    roster = {}
    for person in people:
        pid = person.get('participant_id')
        if not isinstance(pid, str) or not pid.startswith('SYN-') or pid in roster:
            errors.append('synthetic ID missing, non-SYN or duplicate')
            continue
        roster[pid] = person
        if person.get('data_kind') != 'synthetic':
            errors.append(pid+': mixed/unlabelled data_kind')
        if person.get('consent_status') != 'permitted':
            errors.append(pid+': permitted-only roster; delete withdrawn individual data and related rows')
        if person.get('assigned_arm') not in ARMS or person.get('form_order') not in ('A-to-B', 'B-to-A'):
            errors.append(pid+': invalid arm/form order')
        instant(person['baseline_at'])
        for key in ('total_burden_minutes', 'practice_duration_minutes'):
            if person.get(key) is not None and not finite_number(person[key]):
                errors.append(pid+': invalid '+key)
        burden, duration = person.get('total_burden_minutes'), person.get('practice_duration_minutes')
        if finite_number(burden) and finite_number(duration) and burden < duration:
            errors.append(pid+': total burden cannot be below practice duration')
        if person.get('support_offer_id') is not None and (not isinstance(person['support_offer_id'], str) or not person['support_offer_id'].strip()):
            errors.append(pid+': support_offer_id must be nonempty string or null')
    counts = data.get('randomized_n')
    permission = data.get('randomized_aggregate_permitted')
    if type(permission) is not bool:
        errors.append('explicit randomized_aggregate_permitted boolean required')
    if counts is not None:
        if permission is not True:
            errors.append('randomized_n retained without aggregate permission')
        if not isinstance(counts, dict) or set(counts) != set(ARMS) or any(type(v) is not int or v < 0 for v in counts.values()):
            errors.append('randomized_n must contain nonnegative integer A4/B3 counts')
        elif any(counts[a] < sum(p.get('assigned_arm') == a for p in roster.values()) for a in ARMS):
            errors.append('randomized_n below permitted roster')
    keys, response_ids = set(), set()
    for response in responses:
        pid, kind = response.get('participant_id'), response.get('type')
        rid = response.get('response_id')
        if not isinstance(rid, str) or not rid or rid in response_ids:
            errors.append('missing/duplicate response_id')
        response_ids.add(rid)
        if pid not in roster:
            errors.append('response references unknown/deleted ID')
            continue
        person = roster[pid]
        key = (pid, kind)
        if kind not in TYPES or key in keys:
            errors.append('invalid/duplicate participant/type')
            continue
        keys.add(key)
        if response.get('data_kind') != 'synthetic':
            errors.append(str(key)+': mixed/unlabelled response data_kind')
        status = response.get('status')
        if status not in STATUSES:
            errors.append(str(key)+': invalid response status')
        if type(response.get('unaided')) is not bool or type(response.get('observed_blank')) is not bool:
            errors.append(str(key)+': unaided/observed_blank must be boolean')
        received = response.get('received_at')
        baseline = instant(person['baseline_at'])
        when = instant(received) if received is not None else None
        if status != 'received' and not response.get('missing_reason'):
            errors.append(str(key)+': missing/ineligible status requires reason')
        if status == 'missing':
            if when is not None or response.get('observed_blank'):
                errors.append(str(key)+': absent response cannot claim received time/observed blank')
        elif when is None:
            errors.append(str(key)+': existing response requires timestamp')
        if when is not None:
            if when < baseline:
                errors.append(str(key)+': response before baseline')
            day = (when.astimezone(baseline.tzinfo).date()-baseline.date()).days
            if kind == 'baseline' and day != 0:
                errors.append(str(key)+': baseline must be D0')
            if kind == 'paper' and day != 0:
                errors.append(str(key)+': paper must be D0')
            if kind == 'delayed' and ((status == 'received' and not 6 <= day <= 8) or (status == 'out_of_window' and 6 <= day <= 8)):
                errors.append(str(key)+': status inconsistent with D6-8 window')
        order = ('A', 'B') if person['form_order'] == 'A-to-B' else ('B', 'A')
        expected_form = order[0] if kind == 'baseline' else order[1] if kind == 'delayed' else 'practice'
        if response.get('form_id') != expected_form:
            errors.append(str(key)+': form order mismatch')
        if status == 'aided' and (kind == 'paper' or response.get('unaided') is not False):
            errors.append(str(key)+': aided status inconsistent')
        if status == 'out_of_window' and kind != 'delayed':
            errors.append(str(key)+': out_of_window applies only to delayed')
        if status == 'received' and kind != 'paper' and response.get('unaided') is not True:
            errors.append(str(key)+': received baseline/delayed must be unaided')
        maximum = 4 if kind == 'paper' else 3
        ratings = response.get('ratings')
        if not isinstance(ratings, dict) or set(ratings) != {'rater-1', 'rater-2'}:
            errors.append(str(key)+': exactly two rater fields required (null for missing)')
            continue
        consensus = response.get('adjudicated_scores')
        for label, scores in list(ratings.items())+[('adjudicated_scores', consensus)]:
            if scores is not None and not vector(scores, maximum):
                errors.append(str(key)+': invalid four-dimension scores '+label)
            if status != 'received' and scores is not None:
                errors.append(str(key)+': ineligible/missing response cannot retain analysis scores')
            if response.get('observed_blank') and scores is not None and scores != [0]*4:
                errors.append(str(key)+': observed blank must score zero by draft rubric')
        both = all(ratings[r] is not None for r in ratings)
        if status == 'received' and not both:
            warnings.append(str(key)+': incomplete independent coverage; rating gate fails')
        if status == 'received' and consensus is None:
            warnings.append(str(key)+': eligible response unscored; adjudication pending, excluded from observed mean')
        if consensus is not None and not both:
            errors.append(str(key)+': consensus requires both independent ratings')
        if consensus is not None and any(ratings[r] != consensus for r in ratings) and not response.get('adjudication_reason'):
            errors.append(str(key)+': adjudication reason required')
    for pid in roster:
        if {(pid, kind) for kind in TYPES}-keys:
            errors.append(pid+': three explicit response rows required, including missing')
    return {'valid': not errors, 'errors': errors, 'warnings': warnings,
            'permitted_records': len(roster), 'response_records': len(responses),
            'scope': 'Manifest/value consistency only, not human truth, consent authentication or field readiness.'}


def avg(values):
    return statistics.mean(values) if values else None


def quantile(sorted_values, p):
    pos = (len(sorted_values)-1)*p
    low = int(pos)
    high = min(low+1, len(sorted_values)-1)
    return sorted_values[low]+(sorted_values[high]-sorted_values[low])*(pos-low)


def bootstrap(arms):
    if any(len(arms[a]) < 2 for a in ARMS):
        return {'computed': False, 'reason': 'fewer than two observed scores in an arm'}
    rng = random.Random(4101)
    estimates = sorted(avg(rng.choices(arms['A4'], k=len(arms['A4'])))-avg(rng.choices(arms['B3'], k=len(arms['B3']))) for _ in range(10000))
    return {'computed': True, 'resamples': 10000, 'seed': 4101, 'confidence': .95,
            'method': 'participant within-arm percentile; linear quantile interpolation',
            'interval': [quantile(estimates, .025), quantile(estimates, .975)],
            'warning': 'Small observed subset bootstrap does not recover missing outcomes, power or generalizability.'}


def analyze_dataset(data, protocol, mode='synthetic'):
    validation = validate_dataset(data, protocol, mode)
    if not validation['valid']:
        raise ValueError('; '.join(validation['errors']))
    roster = {p['participant_id']: p for p in data['participants']}
    scores = {t: {a: [] for a in ARMS} for t in TYPES}
    rating = {a: {t: {'eligible_responses': 0, 'eligible_unscored_responses': 0, 'expected_dimension_pairs': 0, 'jointly_rated_dimension_pairs': 0, 'matched_dimension_pairs': 0, 'score_differences': []} for t in TYPES} for a in ARMS}
    eligible_delayed = Counter()
    missing_reasons = {a: Counter() for a in ARMS}
    form_counts = {a: Counter() for a in ARMS}
    for p in roster.values():
        form_counts[p['assigned_arm']][p['form_order']] += 1
    for r in data['responses']:
        a = roster[r['participant_id']]['assigned_arm']
        t = r['type']
        if r['status'] != 'received':
            missing_reasons[a][t+':'+r['status']+':'+r['missing_reason']] += 1
            continue
        if t == 'delayed':
            eligible_delayed[a] += 1
        cell = rating[a][t]
        cell['eligible_responses'] += 1
        cell['eligible_unscored_responses'] += r['adjudicated_scores'] is None
        cell['expected_dimension_pairs'] += 4
        r1, r2 = r['ratings']['rater-1'], r['ratings']['rater-2']
        if r1 is not None and r2 is not None:
            cell['jointly_rated_dimension_pairs'] += 4
            cell['matched_dimension_pairs'] += sum(x == y for x, y in zip(r1, r2))
            cell['score_differences'].append({'response_id': r['response_id'], 'rater1_minus_rater2': [x-y for x, y in zip(r1, r2)]})
        if r['adjudicated_scores'] is not None:
            scores[t][a].append(sum(r['adjudicated_scores']))
    for arm in rating.values():
        for cell in arm.values():
            den = cell['expected_dimension_pairs']
            cell['coverage_complete'] = bool(den) and cell['jointly_rated_dimension_pairs'] == den
            cell['exact_agreement_expected_denominator'] = cell['matched_dimension_pairs']/den if den else None
            cell['gate'] = 'unassessable' if not den else 'pass' if cell['coverage_complete'] and cell['matched_dimension_pairs']/den >= .8 else 'fail'
    descriptive = {t: {a: {'n_observed_scored': len(v), 'mean': avg(v), 'median': statistics.median(v) if v else None, 'range': [min(v), max(v)] if v else None} for a, v in byarm.items()} for t, byarm in scores.items()}
    means = [avg(scores['delayed'][a]) for a in ARMS]
    delta = means[0]-means[1] if None not in means else None
    n_permitted = {a: sum(p['assigned_arm'] == a for p in roster.values()) for a in ARMS}
    counts = data.get('randomized_n') if data['randomized_aggregate_permitted'] else None
    completion, bounds = {}, {'computed': False, 'reason': 'authorized randomized aggregate N unavailable'}
    for a in ARMS:
        den = counts[a] if counts else None
        fraction = eligible_delayed[a]/den if den else None
        completion[a] = {'eligible_responses': eligible_delayed[a], 'n_observed_scored': len(scores['delayed'][a]), 'n_permitted': n_permitted[a], 'n_randomized': den, 'fraction': fraction, 'gate': 'unassessable' if fraction is None else 'pass' if fraction >= .8 else 'fail'}
    if counts and all(counts[a] > 0 for a in ARMS):
        arm_bounds = {a: [sum(scores['delayed'][a])/counts[a], (sum(scores['delayed'][a])+12*(counts[a]-len(scores['delayed'][a])))/counts[a]] for a in ARMS}
        bounds = {'computed': True, 'arm_mean_bounds': arm_bounds, 'contrast_bounds': [arm_bounds['A4'][0]-arm_bounds['B3'][1], arm_bounds['A4'][1]-arm_bounds['B3'][0]], 'meaning': 'Missing-outcome range sensitivity, not imputation or confidence interval; no deleted values reused.'}
    burden_by_arm = {}
    for a in ARMS:
        values = [p.get('total_burden_minutes') for p in roster.values() if p['assigned_arm'] == a]
        burden_by_arm[a] = {'n_permitted': len(values), 'within_150': sum(v is not None and v <= 150 for v in values), 'missing': sum(v is None for v in values)}
    total = len(roster)
    passed = sum(v['within_150'] for v in burden_by_arm.values())
    pooled_burden = {'n_permitted': total, 'within_150': passed, 'fraction': passed/total if total else None, 'gate': 'unassessable' if not total else 'pass' if passed/total >= .8 else 'fail', 'by_arm_diagnostic': burden_by_arm}
    durations = {a: [p.get('practice_duration_minutes') for p in roster.values() if p['assigned_arm'] == a] for a in ARMS}
    duration_complete = all(durations[a] and all(v is not None for v in durations[a]) for a in ARMS)
    duration_delta = abs(statistics.median(durations['A4'])-statistics.median(durations['B3'])) if duration_complete else None
    offers = [p.get('support_offer_id') for p in roster.values()]
    offer_complete = bool(offers) and all(v is not None for v in offers) and all(n_permitted.values())
    same_offer = len(set(offers)) == 1 if offer_complete else None
    delivery = {'complete_duration_records': duration_complete, 'absolute_median_practice_difference_minutes': duration_delta, 'same_documented_support_offer': same_offer, 'gate': 'unassessable' if not duration_complete or not offer_complete else 'pass' if duration_delta <= 10 and same_offer else 'fail', 'limitation': 'Recorded offer identifier and duration, not independent delivery verification.'}
    return {'schema_version': 1, 'project': 'triune-portal', 'data_kind': 'synthetic', 'research_hypothesis_tested': False, 'field_feasibility_assessed': False, 'human_mastery_assessed': False,
            'scope': 'Synthetic calculation diagnostics only; no field gate pass or empirical benefit inferred.',
            'validation': validation, 'descriptive': descriptive, 'primary_observed_assigned_arm_contrast': delta,
            'primary_unit': 'points on0-12 scale', 'bootstrap': bootstrap(scores['delayed']), 'missing_outcome_bounds': bounds,
            'completion_diagnostic': completion, 'rating_diagnostic': rating, 'burden_diagnostic': pooled_burden, 'delivery_diagnostic': delivery,
            'form_order_counts': {a: dict(c) for a, c in form_counts.items()}, 'missing_reasons': {a: dict(c) for a, c in missing_reasons.items()},
            'deferred': ['G1 recruitment-window/target and all human readiness/resource gates', 'Expert validation/equating, semantic task authenticity, proctoring, source correctness and actual consent authorization', 'Optional OLS delayed~arm+baseline+form order sensitivity: not implemented, no substitute estimator', 'CSV intake adapter, allocation generation, causal mediation and efficacy/decision automation'],
            'interpretation': 'Available permitted scored subset, not recovered full randomized effect after missing/deletion. Missing is not zero. Null is not equivalence. No real readiness claim.'}


def fixture():
    start = datetime(2026, 1, 1, 9, tzinfo=timezone.utc)
    data = {'schema_version': 1, 'project': 'triune-portal', 'data_kind': 'synthetic', 'research_hypothesis_tested': False,
            'provenance': {'purpose': 'FICTIONAL SOFTWARE CHECK ONLY; invented scores, times and labels; not human observations', 'created_at_utc': datetime.now(timezone.utc).isoformat()},
            'randomized_aggregate_permitted': True, 'randomized_n': {'A4': 2, 'B3': 2}, 'participants': [], 'responses': []}
    delayed = [[3, 2, 2, 2], [2, 2, 2, 1], [2, 1, 1, 2], [1, 1, 1, 1]]
    for i in range(4):
        pid = f'SYN-{i+1:02d}'
        order = 'A-to-B' if i % 2 == 0 else 'B-to-A'
        forms = ['A', 'B'] if i % 2 == 0 else ['B', 'A']
        data['participants'].append({'participant_id': pid, 'data_kind': 'synthetic', 'consent_status': 'permitted', 'assigned_arm': 'A4' if i < 2 else 'B3', 'form_order': order, 'baseline_at': start.isoformat(), 'total_burden_minutes': 130 if i < 3 else None, 'practice_duration_minutes': 90, 'support_offer_id': 'SYN-identical-offer-v1'})
        for t in TYPES:
            scores = delayed[i] if t == 'delayed' else [2, 2, 2, 2] if t == 'paper' else [1, 1, 1, 1]
            missing = i == 3 and t == 'paper'
            when = start+timedelta(days=7) if t == 'delayed' else start+timedelta(hours=2) if t == 'paper' else start
            data['responses'].append({'response_id': pid+'-'+t, 'participant_id': pid, 'data_kind': 'synthetic', 'type': t, 'form_id': forms[0] if t == 'baseline' else forms[1] if t == 'delayed' else 'practice', 'status': 'missing' if missing else 'received', 'missing_reason': 'fictional missing paper for software test' if missing else '', 'received_at': None if missing else when.isoformat(), 'unaided': t != 'paper', 'observed_blank': False, 'ratings': {r: None if missing else scores[:] for r in ('rater-1', 'rater-2')}, 'adjudicated_scores': None if missing else scores[:], 'adjudication_reason': ''})
    return data


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    commands = parser.add_subparsers(dest='command', required=True)
    f = commands.add_parser('fixture'); f.add_argument('--output', required=True, type=Path)
    for name in ('validate', 'analyze'):
        p = commands.add_parser(name); p.add_argument('--input', required=True, type=Path); p.add_argument('--protocol', type=Path, default=PROTOCOL); p.add_argument('--mode', choices=('synthetic', 'real'), default='synthetic')
        if name == 'analyze': p.add_argument('--output', required=True, type=Path)
    args = parser.parse_args(argv)
    try:
        if args.command == 'fixture':
            write_new(args.output, fixture()); print(json.dumps({'created': str(args.output), 'data_kind': 'synthetic'})); return 0
        data, protocol = read(args.input), read(args.protocol)
        if args.command == 'validate':
            result = validate_dataset(data, protocol, args.mode); print(json.dumps(result, indent=2)); return 0 if result['valid'] else 2
        result = analyze_dataset(data, protocol, args.mode)
        if args.output.resolve().is_relative_to(args.input.parent.resolve()) or args.output.resolve() == args.protocol.resolve():
            raise ValueError('output must be outside input directory and cannot overwrite protocol')
        result['provenance'] = {'input_sha256': digest(args.input), 'protocol_sha256': digest(args.protocol), 'code_sha256': digest(__file__), 'python': sys.version, 'run_at_utc': datetime.now(timezone.utc).isoformat()}
        write_new(args.output, result); print(json.dumps({'output': str(args.output), 'data_kind': 'synthetic', 'research_hypothesis_tested': False})); return 0
    except (ValueError, OSError, KeyError, TypeError) as exc:
        print(json.dumps({'status': 'refused', 'reason': str(exc)}), file=sys.stderr); return 2


if __name__ == '__main__':
    raise SystemExit(main())
