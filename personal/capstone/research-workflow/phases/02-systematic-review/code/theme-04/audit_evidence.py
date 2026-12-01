#!/usr/bin/env python3
"""Audit recorded review candidates without estimating unrecorded search totals.

Only Python standard library. Reads researcher JSONs as immutable inputs.
Does not calculate pooled effects, rank dissimilar metrics, or alter selection.
"""
from __future__ import annotations

import argparse
from collections import Counter, defaultdict
import csv
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import sys
import unicodedata

PHASE = Path(__file__).resolve().parents[2]
VALID_DECISIONS = {"include", "exclude", "context", "awaiting_fulltext"}


def normalized_title(value):
    value = unicodedata.normalize("NFKD", str(value or "")).casefold()
    return re.sub(r"[^a-z0-9]+", "", value)


def normalized_doi(value):
    value = str(value or "").strip().lower()
    match = re.search(r"10\.\d{4,9}/[^\s]+", value)
    return match.group(0).rstrip(".,;)") if match else ""


def unpack(payload):
    if isinstance(payload, list):
        rows = payload
    elif isinstance(payload, dict) and isinstance(payload.get("studies"), list):
        rows = payload["studies"]
    elif isinstance(payload, dict) and isinstance(payload.get("records"), list):
        rows = payload["records"]
    else:
        raise ValueError("Expected a study array or an object with studies/records array")
    if not all(isinstance(row, dict) for row in rows):
        raise ValueError("Every study record must be an object")
    return rows


def metric_families(row):
    outcomes = row.get("outcomes") or []
    text = " ".join(str(outcome.get("metric", "")) for outcome in outcomes if isinstance(outcome, dict)).lower()
    groups = []
    for label, pattern in {
        "meaning_or_wellbeing": r"meaning|life satisfaction|flourish|well.?being",
        "academic_grades_or_credits": r"gpa|grade|academic|credit|exam|test performance",
        "retention_or_completion": r"retention|persist|completion|enroll",
        "belonging_or_relationships": r"belong|social|communion|relationship",
        "motivation_or_reported_intention": r"motivat|intention|self.?report|effort",
        "self_regulation_processes": r"planning|schedule.adherence|goal.setting",
        "selfesteem_or_confidence": r"self.esteem|confidence",
        "statement_quality_or_alignment": r"statement|alignment",
        "observed_action_or_learning": r"studying time|study time|behavior|behaviour|learning",
    }.items():
        if re.search(pattern, text):
            groups.append(label)
    return groups or ["other_or_unreported"]


def audit(paths):
    rows = []
    input_hashes = {}
    for path in paths:
        path = path.resolve()
        raw = path.read_bytes()
        input_hashes[path.relative_to(PHASE).as_posix()] = hashlib.sha256(raw).hexdigest()
        for row in unpack(json.loads(raw.decode("utf-8-sig"))):
            rows.append({**row, "_input_file": path.relative_to(PHASE).as_posix()})
    issues = []
    denominator_notes = []
    doi_groups, title_groups, id_groups = defaultdict(list), defaultdict(list), defaultdict(list)
    by_decision = Counter()
    for position, row in enumerate(rows):
        sid = str(row.get("study_id") or f"missing-id-{position}")
        id_groups[sid].append(position)
        doi = normalized_doi(row.get("doi"))
        title = normalized_title(row.get("title"))
        if doi:
            doi_groups[doi].append(sid)
        if title:
            title_groups[title].append(sid)
        decision = row.get("decision")
        by_decision[str(decision)] += 1
        if decision not in VALID_DECISIONS:
            issues.append({"study_id": sid, "kind": "invalid_decision", "value": decision})
        for field in ["study_id", "title", "url", "access", "reason"]:
            if row.get(field) in [None, "", []]:
                issues.append({"study_id": sid, "kind": "missing_field", "field": field})
        if decision == "include":
            sample = row.get("sample")
            if isinstance(sample, dict) and len(sample) > 1:
                denominator_notes.append({"study_id": sid, "recorded_sample_fields": sample,
                                          "instruction": "Preserve distinct recruitment, outcome, cohort, and analysis denominators; do not sum them."})
            for field in ["year", "authors", "design", "population", "sample", "comparator", "findings", "limitations", "quality", "source_locations"]:
                if row.get(field) in [None, "", []]:
                    issues.append({"study_id": sid, "kind": "included_missing_field", "field": field})
            if not doi:
                issues.append({"study_id": sid, "kind": "included_doi_not_recognized"})
            for outcome in row.get("outcomes") or []:
                if not isinstance(outcome, dict):
                    issues.append({"study_id": sid, "kind": "invalid_outcome_object"})
                    continue
                if outcome.get("value") not in [None, "", "unreported", "not reported"] and not outcome.get("source_location"):
                    issues.append({"study_id": sid, "kind": "outcome_missing_location", "metric": outcome.get("metric")})
    duplicate_dois = {key: value for key, value in doi_groups.items() if len(value) > 1}
    duplicate_titles = {key: value for key, value in title_groups.items() if len(value) > 1}
    duplicate_ids = {key: value for key, value in id_groups.items() if len(value) > 1}
    # Canonical keys count papers, not their experiments or outcomes. A paper
    # appearing in both worker files contributes once to unique included papers.
    included = [row for row in rows if row.get("decision") == "include"]
    canonical = defaultdict(list)
    for row in included:
        key = normalized_doi(row.get("doi")) or normalized_title(row.get("title"))
        canonical[key].append(str(row.get("study_id")))
    return {
        "audited_at_utc": datetime.now(timezone.utc).isoformat(),
        "python": sys.version.split()[0],
        "inputs_sha256": input_hashes,
        "recorded_candidate_rows": len(rows),
        "decisions_before_deduplication": dict(sorted(by_decision.items())),
        "unique_paper_keys_all_candidates": len({normalized_doi(row.get("doi")) or normalized_title(row.get("title")) for row in rows}),
        "included_candidate_rows": len(included),
        "unique_included_papers": len(canonical),
        "included_paper_groups": dict(canonical),
        "duplicate_dois": duplicate_dois,
        "duplicate_titles": duplicate_titles,
        "duplicate_ids": duplicate_ids,
        "metric_families_by_included_candidate": {str(row.get("study_id")): metric_families(row) for row in included},
        "denominator_notes": denominator_notes,
        "issues": issues,
        "interpretation_limits": [
            "Counts concern recorded candidates only, not all web search results.",
            "A multi-experiment paper is counted once; overlapping samples are not added.",
            "Keyword metric families are triage hints requiring human/analyst inspection.",
            "No standardized effects, pooled effects, or cross-metric ranking calculated.",
            "Structural audit is not independent verification of source truth or scientific validity."
        ]
    }


def self_check():
    assert normalized_doi("https://doi.org/10.1037/PSPA0000341") == "10.1037/pspa0000341"
    assert unpack([]) == []
    assert normalized_title("A Study: Test!") == normalized_title("a study test")
    try:
        unpack(["invalid"])
    except ValueError:
        pass
    else:
        raise AssertionError("Invalid record type must be rejected")


def audit_final_tables(result):
    tables = {}
    for name in ["search-log.csv", "screening.csv", "evidence-matrix.csv"]:
        with (PHASE / name).open(encoding="utf-8-sig", newline="") as handle:
            tables[name] = list(csv.DictReader(handle))
    summary = json.loads((PHASE / "evidence/coordinator/selection-summary.json").read_text(encoding="utf-8"))
    screening = tables["screening.csv"]
    evidence = tables["evidence-matrix.csv"]
    included_ids = {row["study_id"] for row in screening if row["decision"] == "include"}
    evidence_ids = {row["study_id"] for row in evidence}
    execution_count = sum(int(row.get("execution_count") or 1) for row in tables["search-log.csv"])
    checks = {
        "screening_rows_equal_unique_candidates": len(screening) == result["unique_paper_keys_all_candidates"],
        "screening_ids_unique": len({row["study_id"] for row in screening}) == len(screening),
        "screening_decisions_match_json": dict(Counter(row["decision"] for row in screening)) == result["decisions_before_deduplication"],
        "core_ids_match_summary": included_ids == set(summary["core_report_ids"]),
        "matrix_contains_exactly_core_ids": evidence_ids == included_ids,
        "matrix_has_source_location_for_every_row": all(row["source_location"].strip() for row in evidence),
        "search_rows_match_summary": len(tables["search-log.csv"]) == summary["search_queries_recorded"],
        "outcome_rows_match_summary": len(evidence) == summary["core_outcome_rows"],
        "json_included_count_matches_summary": result["unique_included_papers"] == summary["decisions"]["include"],
        "query_executions_match_summary": execution_count == summary["query_executions_including_repeats"],
    }
    return {
        "checks": checks,
        "passed": all(checks.values()),
        "table_row_counts": {name: len(rows) for name, rows in tables.items()},
        "query_executions_including_repeats": execution_count,
        "sha256": {name: hashlib.sha256((PHASE / name).read_bytes()).hexdigest() for name in tables},
        "note": "Consistency of recorded review files only; not all search results and not independent human screening."
    }


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, action="append")
    parser.add_argument("--output", type=Path, default=PHASE / "evidence/theme-04/reconciliation.json")
    parser.add_argument("--check-csv", action="store_true", help="Check final coordinator CSVs against selection summary")
    args = parser.parse_args()
    self_check()
    paths = args.input or [PHASE / "evidence/theme-02/studies.json", PHASE / "evidence/theme-06/studies.json"]
    missing = [str(path) for path in paths if not path.is_file()]
    if missing:
        parser.error("Research inputs not ready: " + ", ".join(missing))
    result = audit(paths)
    if args.check_csv:
        result["final_table_audit"] = audit_final_tables(result)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({key: result[key] for key in ["recorded_candidate_rows", "included_candidate_rows", "unique_included_papers", "duplicate_dois", "issues"]}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
