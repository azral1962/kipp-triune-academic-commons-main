"""Deterministic metadata audit; no pooling, inferred effect or formal risk score."""
import argparse
import csv
from collections import Counter, defaultdict
from datetime import datetime, timezone
import hashlib
import json
from pathlib import Path
import re
import sys

PHASE = Path(__file__).resolve().parents[2]
STRANDS = ("coordinator", "theme-02", "theme-06")
STATUSES = {"core", "core_preprint", "context", "awaiting_fulltext", "exclude"}
REQUIRED = ("id", "title", "authors", "year", "doi", "url", "status", "access", "design", "population", "n", "intervention", "comparator", "outcomes", "limitations", "implication", "source_locations")


def norm_title(value):
    if value in (None, "", "not_available"):
        return None
    return re.sub(r"[^a-z0-9]", "", str(value).casefold())


def norm_doi(value):
    value = str(value).strip().lower()
    value = re.sub(r"^https?://(dx\.)?doi.org/", "", value)
    return value if value.startswith("10.") else None


def csv_checks(phase, rows):
    files = {}
    for name in ("screening.csv", "evidence-matrix.csv", "search-log.csv"):
        path = phase / name
        if not path.is_file():
            return {"checked": False, "reason": "Final CSVs not all present"}
        with path.open(encoding="utf-8-sig", newline="") as stream:
            files[name] = list(csv.DictReader(stream))
    screen, matrix = files["screening.csv"], files["evidence-matrix.csv"]
    selected = {r["study_id"] for r in screen if r["decision"] in {"core", "core_preprint"}}
    expected = Counter({r["record"]["id"]: len(r["outcomes"]) for r in rows if r["record"].get("id") in selected})
    actual = Counter(r["study_id"] for r in matrix)
    screen_ids = [r["study_id"] for r in screen]
    raw_ids = [r["record"].get("id") for r in rows]
    return {"checked": True, "row_counts": {name: len(value) for name, value in files.items()},
            "screening_decisions": dict(Counter(r["decision"] for r in screen)),
            "screening_ids_match_raw": Counter(screen_ids) == Counter(raw_ids),
            "matrix_outcome_counts_match_selected_raw": actual == expected,
            "expected_matrix_by_id": dict(expected), "actual_matrix_by_id": dict(actual),
            "csv_sha256": {name: hashlib.sha256((phase/name).read_bytes()).hexdigest() for name in files}}


def audit(phase):
    errors, warnings, rows, files = [], [], [], []
    for strand in STRANDS:
        path = phase / "evidence" / strand / "studies.json"
        if not path.is_file():
            errors.append({"type": "missing_dataset", "strand": strand, "path": str(path)})
            continue
        raw = path.read_bytes()
        files.append({"strand": strand, "path": str(path.relative_to(phase)), "sha256": hashlib.sha256(raw).hexdigest()})
        try:
            payload = json.loads(raw.decode("utf-8-sig"))
            studies = payload["studies"]
            if not isinstance(studies, list):
                raise ValueError("studies must be array")
        except (ValueError, KeyError, TypeError) as exc:
            errors.append({"type": "invalid_dataset", "strand": strand, "detail": str(exc)})
            continue
        for study in studies:
            if not isinstance(study, dict):
                errors.append({"type": "invalid_record", "strand": strand})
                continue
            sid = study.get("id", "MISSING")
            missing = [k for k in REQUIRED if k not in study]
            if missing:
                errors.append({"id": sid, "type": "missing_fields", "fields": missing})
            if study.get("status") not in STATUSES:
                errors.append({"id": sid, "type": "invalid_status"})
            if not str(study.get("url", "")).startswith("https://"):
                errors.append({"id": sid, "type": "primary_url_missing_or_nonhttps"})
            if study.get("status") in {"core", "core_preprint"}:
                if not study.get("source_locations") or not study.get("access"):
                    errors.append({"id": sid, "type": "core_access_or_locations_missing"})
                if not study.get("outcomes"):
                    warnings.append({"id": sid, "type": "core_no_extracted_outcome"})
                if study.get("status") == "core" and any(x in str(study.get("url")) for x in ("arxiv.org", "docs.iza.org")):
                    warnings.append({"id": sid, "type": "repository_core_requires_published_version_check"})
            outcomes = study.get("outcomes", [])
            if not isinstance(outcomes, list):
                errors.append({"id": sid, "type": "outcomes_not_array"})
                outcomes = []
            for index, outcome in enumerate(outcomes):
                if not isinstance(outcome, dict):
                    errors.append({"id": sid, "type": "outcome_not_object", "index": index})
                    continue
                missing = [k for k in ("name", "unit", "time", "result", "uncertainty", "location") if not outcome.get(k)]
                if missing:
                    errors.append({"id": sid, "type": "outcome_fields_missing", "index": index, "fields": missing})
            rows.append({"strand": strand, "record": study, "outcomes": outcomes})
    duplicate_groups = {}
    for kind, key in (("id", lambda s: s.get("id")), ("doi", lambda s: norm_doi(s.get("doi"))), ("title", lambda s: norm_title(s.get("title")))):
        groups = defaultdict(list)
        for row in rows:
            value = key(row["record"])
            if value:
                groups[value].append(row["record"].get("id"))
        duplicate_groups[kind] = [{"key": k, "record_ids": v} for k, v in groups.items() if len(v) > 1]
    if duplicate_groups["id"]:
        errors.append({"type": "duplicate_ids", "groups": duplicate_groups["id"]})
    csv_result = csv_checks(phase, rows)
    if csv_result.get("checked") and not (csv_result["screening_ids_match_raw"] and csv_result["matrix_outcome_counts_match_selected_raw"]):
        errors.append({"type": "final_csv_registry_inconsistency", "detail": csv_result})
    return {"generated_at_utc": datetime.now(timezone.utc).isoformat(), "python": sys.version.split()[0],
            "scope": "Three extraction datasets; file/schema/count/duplicate audit. Primary spotchecks in source-checks.json; no formal RoB, retraction surveillance, numeric pooling or participant totals.",
            "complete_inputs": len(files) == 3, "valid_structure": not errors, "input_files": files,
            "counts": {"registry_records": len(rows), "by_strand": dict(Counter(r["strand"] for r in rows)),
                       "by_status": dict(Counter(r["record"].get("status") for r in rows)),
                       "outcome_rows": sum(len(r["outcomes"]) for r in rows),
                       "core_outcome_rows": sum(len(r["outcomes"]) for r in rows if r["record"].get("status") in {"core", "core_preprint"})},
            "duplicates": duplicate_groups, "errors": errors, "warnings": warnings, "final_csv_checks": csv_result,
            "units": [{"id": r["record"].get("id"), "status": r["record"].get("status"), "sample_description": r["record"].get("n"), "outcome_units": [o.get("unit") for o in r["outcomes"] if isinstance(o, dict)]} for r in rows],
            "restrictions": ["Do not sum participants across papers, cohorts, sessions or historical observations", "No cross-construct ranking or shared standardized-effect pooling", "Exact DOI/title duplicates flagged, not automatically deleted; cohort overlap needs source judgment", "Core/preprint/access decisions preserved from workers; source spotchecks do not validate every claim"]}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", type=Path, default=PHASE)
    parser.add_argument("--output", type=Path, required=True)
    args = parser.parse_args()
    result = audit(args.phase)
    args.output.parent.mkdir(parents=True, exist_ok=True)
    args.output.write_text(json.dumps(result, ensure_ascii=False, indent=2)+"\n", encoding="utf-8")
    print(json.dumps({"valid_structure": result["valid_structure"], "complete_inputs": result["complete_inputs"], "counts": result["counts"], "errors": len(result["errors"]), "warnings": len(result["warnings"])}))
    return 0 if result["valid_structure"] and result["complete_inputs"] else 2


if __name__ == "__main__":
    raise SystemExit(main())
