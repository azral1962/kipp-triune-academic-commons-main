"""Consolidate actual Phase02 records; no generated study findings or pooled effects."""
import csv
import json
import re
from collections import Counter
from pathlib import Path

BASE = Path(__file__).resolve().parents[1]
SOURCES = [BASE / 'evidence' / name for name in ['theme-02', 'theme-06', 'coordinator']]


def read(path):
    value = json.loads(path.read_text(encoding='utf-8-sig'))
    if isinstance(value, dict):
        return value.get('studies', value.get('searches', value.get('records', [])))
    return value


def text(value):
    if value is None:
        return 'unreported'
    if isinstance(value, str):
        return value
    return json.dumps(value, ensure_ascii=False, sort_keys=True)


def write_csv(name, fields, rows):
    with (BASE / name).open('w', encoding='utf-8', newline='') as handle:
        writer = csv.DictWriter(handle, fieldnames=fields)
        writer.writeheader()
        writer.writerows(rows)


def key(study):
    doi = str(study.get('doi') or '').lower().strip()
    doi = re.sub(r'^https?://(dx\.)?doi.org/', '', doi).rstrip('/ .')
    return doi or re.sub(r'\W+', '', study['title'].lower())


def main():
    raw_studies, searches = [], []
    for folder in SOURCES:
        for study in read(folder / 'studies.json'):
            raw_studies.append(dict(study, record_file=(folder / 'studies.json').relative_to(BASE).as_posix(),
                                    record_worker=folder.name))
        for search in read(folder / 'searches.json'):
            searches.append(dict(search, record_file=(folder / 'searches.json').relative_to(BASE).as_posix(),
                                 record_worker=folder.name))
    grouped = {}
    for study in raw_studies:
        grouped.setdefault(key(study), []).append(study)
    rank = {'include': 4, 'context': 3, 'awaiting_fulltext': 2, 'exclude': 1}
    studies = []
    changes = []
    for identity, records in grouped.items():
        chosen = max(records, key=lambda record: rank[record['decision']]).copy()
        chosen['aliases'] = [record['study_id'] for record in records]
        chosen['raw_records'] = [{'path': r['record_file'], 'study_id': r['study_id'],
                                  'decision': r['decision']} for r in records]
        # Conservative access adjudication, recorded explicitly rather than altering
        # the researcher's frozen extraction or transferring preprint estimates.
        if chosen['study_id'] == 'A05':
            changes.append({'study_id': 'A05', 'from': chosen['decision'], 'to': 'awaiting_fulltext',
                            'reason': 'Strict primary synthesis requires sufficiently accessible journal-version Methods/Results; indexed sections and older manuscript retained as access-limited candidate.'})
            chosen['decision'] = 'awaiting_fulltext'
            chosen['reason'] = changes[-1]['reason']
        if chosen['study_id'] == 'A04':
            chosen.setdefault('sample', {})['final_exam_observations'] = 2076
            chosen['coordinator_annotation'] = 'Final-exam N2076 independently checked by Theme04 in Table4; distinct from survey uptake and target population.'
        if chosen['study_id'] == 'N12':
            chosen['year'] = None
            chosen['coordinator_annotation'] = 'Candidate year unverified; withheld pending full metadata confirmation.'
        if chosen['study_id'] == 'A01':
            chosen['coordinator_annotation'] = 'Author page explicitly labels corrected September12,2024 supplement for TableS6; coordinator accessed supplement. Journal erratum narrative403. No corrected interval guessed.'
        studies.append(chosen)
    screening = []
    for study in studies:
        screening.append({'study_id': study['study_id'], 'title': study['title'],
                          'doi_or_url': study.get('doi') or study['url'],
                          'stage': 'full_text_assessment' if study['decision'] == 'include' else 'record_and_access_assessment',
                          'decision': study['decision'], 'reason': study['reason'],
                          'reviewer': study['record_worker'] + '; coordinator adjudication',
                          'source_record': text(study['raw_records'])})
    fields = 'study_id,title,doi_or_url,stage,decision,reason,reviewer,source_record'.split(',')
    write_csv('screening.csv', fields, screening)
    log_rows = []
    for search in searches:
        urls = search.get('returned_urls', [])
        log_rows.append({'search_id': search['record_worker'] + '-' + search['search_id'],
                         'database': search.get('engine', 'web search tool'),
                         'searched_at': search.get('searched_at', '2026-12-01 Asia/Jakarta'),
                         'exact_query': search['exact_query'],
                         'filters': 'Eligibility manually screened:2000–2026-12-01;English/Indonesian. Search kind:' + search.get('kind', 'unreported'),
                         'result_count': len(urls), 'records_path': search['record_file'],
                         'limitations': 'result_count counts recorded surfaced/selected URLs, NOT all engine hits and NOT necessarily all opened. ' + search.get('limitations', ''),
                         'execution_count': search.get('execution_count', 1)})
    assert len({row['search_id'] for row in log_rows}) == len(log_rows)
    write_csv('search-log.csv', 'search_id,database,searched_at,exact_query,filters,result_count,records_path,limitations,execution_count'.split(','), log_rows)
    matrix = []
    for study in studies:
        if study['decision'] != 'include':
            continue
        for outcome in study.get('outcomes') or [{}]:
            matrix.append({'study_id': study['study_id'], 'verified_source': study['url'],
                           'source_location': text(outcome.get('source_location') or study.get('source_locations')),
                           'solution': study['title'], 'mechanism': text(study.get('findings')),
                           'study_design': text(study.get('design')),
                           'dataset_or_sample': text({'population': study.get('population'), 'sample': study.get('sample')}),
                           'baseline': text(study.get('comparator')), 'metric': text(outcome.get('metric')),
                           'value': text(outcome.get('value')), 'unit': text(outcome.get('unit')),
                           'uncertainty': text(outcome.get('uncertainty')),
                           'limitations': text(study.get('limitations')),
                           'quality_assessment': text(study.get('quality')),
                           'recommendations': text(study.get('recommendations')),
                           'access': text(study.get('access')),
                           'correction_note': text(study.get('coordinator_annotation'))})
    write_csv('evidence-matrix.csv', 'study_id,verified_source,source_location,solution,mechanism,study_design,dataset_or_sample,baseline,metric,value,unit,uncertainty,limitations,quality_assessment,recommendations,access,correction_note'.split(','), matrix)
    summary = {'candidate_records_before_deduplication': len(raw_studies), 'unique_candidate_reports': len(studies),
               'duplicate_records': len(raw_studies) - len(studies), 'decisions': dict(Counter(s['decision'] for s in studies)),
               'core_report_ids': [s['study_id'] for s in studies if s['decision'] == 'include'],
               'search_queries_recorded': len(searches), 'core_outcome_rows': len(matrix),
               'query_executions_including_repeats': sum(row['execution_count'] for row in log_rows),
               'adjudications': changes,
               'scope': 'Counts of actual retained candidate reports; not all search hits or independent trials. No sample sizes or incompatible effects pooled.'}
    out = BASE / 'evidence/coordinator'
    (out / 'consolidated-studies.json').write_text(json.dumps(studies, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    (out / 'selection-summary.json').write_text(json.dumps(summary, ensure_ascii=False, indent=2) + '\n', encoding='utf-8')
    print(json.dumps(summary, ensure_ascii=False, indent=2))


if __name__ == '__main__':
    main()
