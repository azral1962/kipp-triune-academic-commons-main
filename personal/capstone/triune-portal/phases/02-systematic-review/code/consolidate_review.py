"""Rebuild review tables from preserved original extraction/search records."""
from pathlib import Path
import collections
import csv
import hashlib
import json
import re

BASE = Path(__file__).resolve().parents[1]


def read(path):
    return json.loads(path.read_text(encoding='utf-8'))


def flat(value):
    if isinstance(value, list):
        return '; '.join(flat(x) for x in value)
    if isinstance(value, dict):
        return json.dumps(value, ensure_ascii=False, sort_keys=True)
    return str(value) if value is not None else 'not_available'


def csv_out(name, fields, rows):
    with (BASE / name).open('w', encoding='utf-8', newline='') as stream:
        writer = csv.DictWriter(stream, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def study_key(study):
    doi = str(study.get('doi', '')).strip().lower()
    title = str(study.get('title', '')).strip().lower()
    if doi not in ('', 'not_available', 'none'):
        return 'doi:' + doi
    if title not in ('', 'not_available'):
        return 'title:' + re.sub(r'\W+', '', title)
    return 'url:' + str(study.get('url'))


def main():
    source_paths = [BASE / f'evidence/{strand}/studies.json' for strand in ('theme-02', 'theme-06', 'coordinator')]
    search_paths = [BASE / f'evidence/{strand}/searches.json' for strand in ('theme-02', 'theme-06', 'coordinator')]
    studies, seen, screen, outcomes, searches = [], {}, [], [], []
    # Prefer an inspected full source over an excluded cross-reference encountered first.
    rank = {'core': 0, 'core_preprint': 1, 'context': 2, 'awaiting_fulltext': 3, 'exclude': 4}
    candidates = [s for path in source_paths for s in read(path)['studies']]
    for candidate in sorted(candidates, key=lambda s: rank.get(s['status'], 9)):
        seen.setdefault(study_key(candidate), candidate['id'])
    for source in source_paths:
        for raw in read(source)['studies']:
            study = dict(raw)
            study['source_record'] = source.relative_to(BASE).as_posix()
            doi = str(study.get('doi', '')).strip().lower()
            usable_doi = doi not in ('', 'not_available', 'none')
            key = study_key(study)
            if key in seen and seen[key] != study['id']:
                study['duplicate_of'] = seen[key]
                study['status'] = 'duplicate'
            else:
                seen[key] = study['id']
            studies.append(study)
            status = study['status']
            screen.append({'study_id': study['id'], 'title': study.get('title', 'not_available'),
                           'doi_or_url': study.get('doi') if usable_doi else study.get('url'),
                           'stage': 'fulltext_or_access_assessment', 'decision': status,
                           'reason': flat(study.get('access')) + '; ' + flat(study.get('limitations', [])),
                           'reviewer': 'AI strand worker; coordinator integration; audit is not independent human screening',
                           'source_record': study['source_record']})
            if status in ('core', 'core_preprint'):
                for outcome in study.get('outcomes', []):
                    outcomes.append({'study_id': study['id'], 'verified_source': study.get('url'),
                                     'source_location': outcome.get('location', 'not_available'),
                                     'solution': flat(study.get('intervention')), 'mechanism': 'Reviewer design implication, not demonstrated mechanism: ' + flat(study.get('implication')),
                                     'study_design': flat(study.get('design')),
                                     'dataset_or_sample': flat(study.get('population')) + '; N=' + flat(study.get('n')),
                                     'baseline': flat(study.get('comparator')), 'metric': str(outcome.get('name')) + ' [' + str(outcome.get('time', 'time not_available')) + ']',
                                     'value': flat(outcome.get('result')), 'unit': flat(outcome.get('unit')),
                                     'uncertainty': flat(outcome.get('uncertainty')),
                                     'limitations': flat(study.get('limitations', [])),
                                     'quality_assessment': status + '; ' + flat(study.get('access')) + '; descriptive appraisal only',
                                     'recommendations': 'Reviewer inference, not effect finding: ' + flat(study.get('implication'))})
    for source in search_paths:
        raw = read(source)
        entries = raw if isinstance(raw, list) else raw['searches']
        for row in entries:
            searches.append({'search_id': f'Q{len(searches)+1:03d}', 'database': 'Web search',
                             'searched_at': row.get('date', 'not_available'), 'exact_query': row['query'],
                             'filters': 'Protocol v1 scope; search tool ranking, not exhaustive database export',
                             'result_count': 'not_available', 'records_path': source.relative_to(BASE).as_posix(),
                             'limitations': flat(row.get('limitations', 'No total-hit count or exhaustive result universe available'))})
    csv_out('search-log.csv', ['search_id','database','searched_at','exact_query','filters','result_count','records_path','limitations'], searches)
    csv_out('screening.csv', ['study_id','title','doi_or_url','stage','decision','reason','reviewer','source_record'], screen)
    csv_out('evidence-matrix.csv', ['study_id','verified_source','source_location','solution','mechanism','study_design','dataset_or_sample','baseline','metric','value','unit','uncertainty','limitations','quality_assessment','recommendations'], outcomes)
    destination = BASE / 'evidence/coordinator'
    destination.mkdir(exist_ok=True)
    (destination / 'registry.json').write_text(json.dumps({'studies': studies}, ensure_ascii=False, indent=2), encoding='utf-8')
    summary = {'candidate_records': len(studies), 'unique_reports_after_dedup': sum(s['status'] != 'duplicate' for s in studies), 'status_counts': dict(collections.Counter(s['status'] for s in studies)),
               'outcome_rows': len(outcomes), 'query_records': len(searches),
               'limits': ['Counts concern assessed candidates, not all search hits',
                          'Core includes heterogeneous empirical designs, not equivalent independent randomized trials',
                          'No sum of participants or pooled effect'],
               'source_hashes': {p.relative_to(BASE).as_posix(): hashlib.sha256(p.read_bytes()).hexdigest() for p in source_paths + search_paths}}
    (destination / 'selection-summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2), encoding='utf-8')
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
