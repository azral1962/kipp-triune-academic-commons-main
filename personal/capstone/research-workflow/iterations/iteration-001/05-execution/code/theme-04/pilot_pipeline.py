#!/usr/bin/env python3
"""Prospective pilot calculation tools. Synthetic checks are not human results.

CLI: fixture --output FILE; validate --input FILE --protocol FILE [--mode
synthetic|real]; analyze adds --output FILE. Standard library only. No recruitment,
allocation, network, file deletion, or human-readiness approval is performed.
"""
from __future__ import annotations

import argparse
from collections import Counter
from datetime import datetime, timedelta, timezone
import hashlib
import json
from pathlib import Path
import random
import statistics
import sys

PHASE = Path(__file__).resolve().parents[2]
DEFAULT_PROTOCOL = PHASE.parent / "04-proposal/evaluation-plan.json"
STATUSES = {"verified", "observed_not_met", "self_report_only", "missing_evidence", "unassessable", "not_committed"}
UNKNOWN_ACTION = {"self_report_only", "missing_evidence", "unassessable"}
RATERS = ("rater-1", "rater-2")


def read_json(path):
    return json.loads(Path(path).read_text(encoding="utf-8-sig"))


def write_json(path, value):
    path = Path(path)
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(json.dumps(value, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")


def sha256(path):
    return hashlib.sha256(Path(path).read_bytes()).hexdigest()


def timestamp(value):
    parsed = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if parsed.tzinfo is None:
        raise ValueError("timestamp requires timezone")
    return parsed


def safe_path(base_dir, value):
    base = Path(base_dir).resolve()
    path = (base / value).resolve()
    if not path.is_relative_to(base):
        raise ValueError("artifact path escapes input directory")
    return path


def protocol_checks(protocol, mode):
    errors = []
    if mode not in {"synthetic", "real"}:
        errors.append("mode must be synthetic or real")
    if protocol.get("design", {}).get("scheduled_slots_per_participant") != 4:
        errors.append("unsupported protocol: expected four scheduled slots")
    interval = protocol.get("analysis", {}).get("interval", {})
    if (interval.get("resamples"), interval.get("confidence"), interval.get("seed")) != (10000, 0.95, 20261201):
        errors.append("unsupported bootstrap parameters; review protocol before changing algorithm")
    if mode == "real" and protocol.get("readiness", {}).get("field_execution") != "ready":
        errors.append("real execution refused: protocol field_execution is not ready")
    return errors


def validate_dataset(data, base_dir, protocol, mode="synthetic"):
    """Return errors/warnings without mutating data or interpreting missing as behavior."""
    try:
        return _validate_dataset(data, base_dir, protocol, mode)
    except (TypeError, AttributeError, IndexError, KeyError) as exc:
        return {"valid": False, "errors": [f"malformed schema: {type(exc).__name__}: {exc}"], "warnings": [],
                "scope": "Malformed structure refused before analysis; no repairs or imputations performed."}


def _validate_dataset(data, base_dir, protocol, mode):
    errors = protocol_checks(protocol, mode)
    warnings = []
    if not isinstance(data, dict):
        return {"valid": False, "errors": errors + ["dataset must be object"], "warnings": []}
    if data.get("schema_version") != 1:
        errors.append("unsupported dataset schema_version")
    if data.get("data_kind") != mode:
        errors.append("data_kind must match execution mode")
    if not isinstance(data.get("provenance"), dict) or not data["provenance"].get("purpose"):
        errors.append("explicit provenance purpose required")
    participants = data.get("participants")
    slots = data.get("slots")
    transfers = data.get("transfers")
    if not all(isinstance(x, list) for x in [participants, slots, transfers]):
        return {"valid": False, "errors": errors + ["participants/slots/transfers must be arrays"], "warnings": warnings}
    roster = {}
    for participant in participants:
        if not isinstance(participant, dict):
            errors.append("participant record must be object")
            continue
        pid = participant.get("participant_id")
        if not isinstance(pid, str) or not pid or pid in roster:
            errors.append("missing/duplicate participant_id")
            continue
        roster[pid] = participant
        if participant.get("assigned_arm") not in {"A", "B"}:
            errors.append(f"{pid}: invalid assigned_arm")
        if participant.get("consent_status") != "permitted":
            errors.append(f"{pid}: roster may contain only permitted records; remove deleted individualized data")
        if participant.get("consent_status") == "permitted" and participant.get("form_order") not in [["form-1", "form-2"], ["form-2", "form-1"]]:
            errors.append(f"{pid}: two-form order required")
    if not roster:
        errors.append("empty participant roster")
    counts = data.get("allocation_counts")
    aggregate_permitted = data.get("aggregate_counts_permitted") is True
    if counts is not None:
        if not aggregate_permitted:
            errors.append("allocation_counts supplied although aggregate retention not permitted")
        elif not isinstance(counts, dict) or set(counts) != {"A", "B"} or any(type(v) is not int or v < 0 for v in counts.values()):
            errors.append("invalid allocation_counts")
        elif any(counts[a] < sum(p.get("assigned_arm") == a for p in roster.values()) for a in ("A", "B")):
            errors.append("allocation counts below permitted roster size")
    if mode == "real" and counts != {"A": 12, "B": 12}:
        errors.append("real analysis requires permitted aggregate planned allocation24/12perarm; unsupported otherwise")
    grid = set()
    for slot in slots:
        if not isinstance(slot, dict):
            errors.append("slot record must be object")
            continue
        pid = slot.get("participant_id")
        person = roster.get(pid)
        if not person:
            errors.append(f"slot references unknown participant:{pid}")
            continue
        if person.get("consent_status") != "permitted":
            errors.append(f"{pid}: withdrawn/deleted participant still has slot data")
            continue
        cycle, number = slot.get("cycle"), slot.get("slot")
        if type(cycle) is not int or type(number) is not int or cycle not in {1, 2} or number not in {1, 2}:
            errors.append(f"{pid}: invalid cycle/slot range")
            continue
        key = (pid, cycle, number)
        if key in grid:
            errors.append(f"duplicate slot:{key}")
        grid.add(key)
        status = slot.get("status")
        if status not in STATUSES:
            errors.append(f"{key}: invalid status")
        ratings = slot.get("ratings", {})
        if not isinstance(ratings, dict) or any(value not in STATUSES for value in ratings.values()):
            errors.append(f"{key}: invalid rater statuses")
            ratings = {}
        if any(rater not in ratings for rater in RATERS):
            warnings.append(f"{key}: missing independent rating; agreement gate cannot pass")
        if all(rater in ratings for rater in RATERS) and (ratings[RATERS[0]] != ratings[RATERS[1]] or status != ratings[RATERS[0]]) and not slot.get("adjudication_reason"):
            errors.append(f"{key}: differing ratings/status require adjudication reason")
        artifact = slot.get("artifact")
        if status == "not_committed":
            if slot.get("commitment_at") or artifact:
                errors.append(f"{key}: not_committed cannot claim commitment/artifact")
            continue
        try:
            deadline = timestamp(slot["deadline"])
            commitment = timestamp(slot["commitment_at"])
            if commitment > deadline:
                errors.append(f"{key}: commitment after deadline")
        except (ValueError, TypeError, KeyError, AttributeError):
            errors.append(f"{key}: invalid commitment/deadline timestamp")
            continue
        required = slot.get("required_components")
        if not isinstance(required, list) or not required or not all(isinstance(x, str) and x for x in required):
            errors.append(f"{key}: frozen completion components required")
            required = []
        if status == "verified" and (not artifact or any(rater not in ratings for rater in RATERS)):
            errors.append(f"{key}: verified requires artifact and two ratings")
        if artifact:
            try:
                if not isinstance(artifact, dict):
                    raise ValueError("artifact reference must be object")
                path = safe_path(base_dir, artifact["path"])
                if not path.is_file() or sha256(path) != artifact.get("sha256"):
                    raise ValueError("artifact missing/hash mismatch")
                packet = read_json(path)
                if packet.get("data_kind") != mode or (packet.get("participant_id"), packet.get("cycle"), packet.get("slot")) != key:
                    raise ValueError("artifact identity/data_kind mismatch")
                started = timestamp(packet["action_started_at"])
                done = timestamp(packet["action_completed_at"])
                if not commitment <= started <= done <= deadline:
                    raise ValueError("artifact action outside commitment/deadline interval")
                components = packet.get("completed_components")
                if not isinstance(components, list):
                    raise ValueError("artifact components must be list")
                if status == "verified" and (not required or not set(required).issubset(components)):
                    raise ValueError("verified artifact lacks required completion components")
            except (OSError, ValueError, TypeError, KeyError, AttributeError) as exc:
                errors.append(f"{key}: {exc}")
        elif status == "observed_not_met":
            errors.append(f"{key}: observed_not_met requires observable artifact")
    for pid, person in roster.items():
        if person.get("consent_status") == "permitted" and {(pid, c, s) for c in (1, 2) for s in (1, 2)} - grid:
            errors.append(f"{pid}: exactly four explicit scheduled slots required, including missing/uncommitted")
    transfer_keys = set()
    for transfer in transfers:
        if not isinstance(transfer, dict):
            errors.append("transfer record must be object")
            continue
        pid, point = transfer.get("participant_id"), transfer.get("timepoint")
        person = roster.get(pid)
        if not person or person.get("consent_status") != "permitted":
            errors.append(f"{pid}: transfer for unknown/withdrawn participant")
            continue
        key = (pid, point)
        if point not in {"pre", "post"} or key in transfer_keys:
            errors.append(f"{key}: invalid/duplicate transfer key")
            continue
        transfer_keys.add(key)
        order = person.get("form_order")
        expected_form = order[point == "post"] if isinstance(order, list) and len(order) == 2 else None
        if transfer.get("form_id") != expected_form:
            errors.append(f"{key}: form order mismatch")
        if transfer.get("unaided") is not True:
            warnings.append(f"{key}: unaided condition not verified; score excluded")
        ratings = transfer.get("ratings", {})
        scores = transfer.get("scores")
        if not isinstance(ratings, dict):
            errors.append(f"{key}: transfer ratings must be object")
            continue
        for label, values in list(ratings.items()) + [("scores", scores)]:
            if values is not None and (not isinstance(values, list) or len(values) != 4 or any(type(v) is not int or not 0 <= v <= 2 for v in values)):
                errors.append(f"{key}: {label} must contain four integer scores0..2 or null")
        if any(rater not in ratings or ratings[rater] is None for rater in RATERS):
            warnings.append(f"{key}: missing transfer rating; agreement gate cannot pass")
        if scores is not None and (any(rater not in ratings or ratings[rater] is None for rater in RATERS)):
            errors.append(f"{key}: consensus transfer score requires two original ratings")
        if scores is not None and any(ratings.get(rater) != scores for rater in RATERS) and not transfer.get("adjudication_reason"):
            errors.append(f"{key}: transfer adjudication reason required")
    return {"valid": not errors, "errors": errors, "warnings": warnings,
            "participant_records": len(roster), "slot_records": len(slots), "transfer_records": len(transfers),
            "scope": "File/provenance contract only; artifact contents and ratings do not independently establish human truth/readiness."}


def mean(values):
    return statistics.mean(values) if values else None


def percentile(ordered, probability):
    position = (len(ordered) - 1) * probability
    lo = int(position)
    hi = min(lo + 1, len(ordered) - 1)
    return ordered[lo] + (ordered[hi] - ordered[lo]) * (position - lo)


def bootstrap_delta(arms, protocol):
    options = protocol["analysis"]["interval"]
    if any(len(arms[arm]) < 2 for arm in ("A", "B")):
        return {"computed": False, "reason": "fewer than two permitted participants in an arm"}
    rng = random.Random(options["seed"])
    estimates = sorted(mean(rng.choices(arms["A"], k=len(arms["A"]))) - mean(rng.choices(arms["B"], k=len(arms["B"])))
                       for _ in range(options["resamples"]))
    alpha = (1 - options["confidence"]) / 2
    return {"computed": True, "method": "participant-stratified percentile bootstrap", "resamples": options["resamples"],
            "seed": options["seed"], "confidence": options["confidence"],
            "interval": [percentile(estimates, alpha), percentile(estimates, 1-alpha)],
            "limitation": "Exploratory; synthetic demonstration is not an empirical intervention effect."}


def analyze_dataset(data, base_dir, protocol, mode="synthetic"):
    validation = validate_dataset(data, base_dir, protocol, mode)
    if not validation["valid"]:
        raise ValueError("; ".join(validation["errors"]))
    retained = [p for p in data["participants"] if p["consent_status"] == "permitted"]
    participant_results, arms = [], {"A": [], "B": []}
    upper_arms, complete_arms = {"A": [], "B": []}, {"A": [], "B": []}
    status_counts = {"A": Counter(), "B": Counter()}
    slot_agreement = {arm: {"scheduled": 0, "jointly_rated": 0, "matched": 0, "eligible_existing_artifacts": 0, "existing_artifacts_with_two_ratings": 0} for arm in arms}
    transfer_summary = {arm: {"pre": [], "post": [], "paired_changes": [], "expected_records": 0, "existing_records": 0, "missing_records": 0, "expected_dimension_pairs": 0, "eligible_dimension_pairs": 0, "jointly_rated_dimensions": 0, "matched_dimensions": 0} for arm in arms}
    for person in retained:
        pid, arm = person["participant_id"], person["assigned_arm"]
        slots = [s for s in data["slots"] if s["participant_id"] == pid]
        statuses = Counter(s["status"] for s in slots)
        verified = statuses["verified"] / 4
        upper = (statuses["verified"] + sum(statuses[x] for x in UNKNOWN_ACTION)) / 4
        participant_results.append({"participant_id": pid, "assigned_arm": arm, "verified_action_proportion": verified,
                                    "documented_lower": verified, "unknown_action_upper": upper, "statuses": dict(statuses)})
        arms[arm].append(verified)
        upper_arms[arm].append(upper)
        if all(s["status"] in {"verified", "observed_not_met"} for s in slots):
            complete_arms[arm].append(verified)
        status_counts[arm].update(statuses)
        for slot in slots:
            entry = slot_agreement[arm]
            entry["scheduled"] += 1
            both = all(rater in slot.get("ratings", {}) for rater in RATERS)
            if slot.get("artifact"):
                entry["eligible_existing_artifacts"] += 1
                entry["existing_artifacts_with_two_ratings"] += both
            if both:
                entry["jointly_rated"] += 1
                entry["matched"] += slot["ratings"][RATERS[0]] == slot["ratings"][RATERS[1]]
        scores = {}
        transfer_summary[arm]["expected_records"] += 2
        transfer_summary[arm]["expected_dimension_pairs"] += 8
        for transfer in [t for t in data["transfers"] if t["participant_id"] == pid]:
            entry = transfer_summary[arm]
            entry["existing_records"] += 1
            entry["eligible_dimension_pairs"] += 4
            ratings = transfer.get("ratings", {})
            if all(isinstance(ratings.get(r), list) for r in RATERS):
                entry["jointly_rated_dimensions"] += 4
                entry["matched_dimensions"] += sum(a == b for a, b in zip(ratings[RATERS[0]], ratings[RATERS[1]]))
            if transfer["unaided"] is True and transfer.get("scores") is not None:
                score = sum(transfer["scores"])
                entry[transfer["timepoint"]].append(score)
                scores[transfer["timepoint"]] = score
        if set(scores) == {"pre", "post"}:
            transfer_summary[arm]["paired_changes"].append(scores["post"] - scores["pre"])
    arm_summary = {}
    for arm in arms:
        arm_summary[arm] = {"permitted_n": len(arms[arm]), "mean_verified_action_proportion": mean(arms[arm]),
                            "median": statistics.median(arms[arm]) if arms[arm] else None,
                            "range": [min(arms[arm]), max(arms[arm])] if arms[arm] else None,
                            "statuses": dict(status_counts[arm]), "ascertainment_retained":
                                (status_counts[arm]["verified"] + status_counts[arm]["observed_not_met"]) / (4*len(arms[arm])) if arms[arm] else None,
                            "unknown_action_mean_upper": mean(upper_arms[arm])}
    delta = mean(arms["A"]) - mean(arms["B"]) if all(arms.values()) else None
    bounds = ([mean(arms["A"]) - mean(upper_arms["B"]), mean(upper_arms["A"]) - mean(arms["B"])]) if all(arms.values()) else None
    withdrawal_bounds = {"computed": False, "reason": "aggregate allocation counts not permitted/provided"}
    if data.get("aggregate_counts_permitted") is True and data.get("allocation_counts") and all(data["allocation_counts"][a] > 0 for a in arms):
        arm_bounds = {}
        for arm in arms:
            total = data["allocation_counts"][arm]
            removed = total - len(arms[arm])
            arm_bounds[arm] = [sum(arms[arm])/total, (sum(arms[arm])+removed)/total]
        withdrawal_bounds = {"computed": True, "arm_mean_bounds": arm_bounds,
                             "delta_bounds": [arm_bounds["A"][0]-arm_bounds["B"][1], arm_bounds["A"][1]-arm_bounds["B"][0]],
                             "scope": "Withdrawn-only sensitivity per protocol; retained unknown-status bounds reported separately; deleted data never reused."}
    for arm, entry in transfer_summary.items():
        entry["missing_records"] = entry["expected_records"] - entry["existing_records"]
        entry["missing_usable_pre_scores"] = len(arms[arm]) - len(entry["pre"])
        entry["missing_usable_post_scores"] = len(arms[arm]) - len(entry["post"])
        entry["mean_pre"] = mean(entry["pre"])
        entry["mean_post"] = mean(entry["post"])
        entry["mean_paired_change"] = mean(entry["paired_changes"])
    return {"schema_version": 1, "data_kind": mode, "purpose": data["provenance"]["purpose"],
            "empirical_effect_assessed": mode == "real", "human_mastery_assessed": False,
            "field_feasibility": {"assessed": False, "reason": "Software-only summary does not verify human prerequisites, delivery, burden or field gates."},
            "validation": validation, "participants": participant_results, "arms": arm_summary,
            "delta_verified_action_proportion": delta, "delta_percentage_points": None if delta is None else 100*delta,
            "bootstrap": bootstrap_delta(arms, protocol), "retained_unknown_status_delta_bounds": bounds,
            "fully_observed_participant_means": {arm: {"n": len(values), "mean": mean(values)} for arm, values in complete_arms.items()},
            "withdrawal_sensitivity": withdrawal_bounds, "transfer": transfer_summary, "slot_rating_counts": slot_agreement,
            "unsupported": ["No automatic human feasibility/benefit gate decision", "No field recruitment/allocation or readiness approval",
                            "No CSV form adapter or semantic verification of task truth", "No expert validation of transfer forms",
                            "No numerical score-bound sensitivity for missing transfer pairs implemented; report missing/pair denominators explicitly"],
            "interpretation": "Synthetic outputs test calculations/provenance only. Missing verification is not evidence that behavior did not occur. Permitted-subset contrast is not recovered full ITT after deletion."}


def build_fixture(output):
    """Write four explicitly fictional cases,16slots, and labelled artifact packets."""
    output = Path(output).resolve()
    if output.exists():
        raise ValueError("fixture already exists; refusing overwrite")
    artifact_dir = output.parent / "synthetic-artifacts"
    if artifact_dir.exists() and any(artifact_dir.iterdir()):
        raise ValueError("synthetic artifact directory nonempty; refusing overwrite")
    artifact_dir.mkdir(parents=True, exist_ok=True)
    data = {"schema_version": 1, "data_kind": "synthetic", "provenance": {"purpose": "SYNTHETIC SOFTWARE CHECK ONLY; four fictional coded cases,not participants",
            "generator": "pilot_pipeline.py build_fixture", "created_at_utc": datetime.now(timezone.utc).isoformat(), "timeline": "All action timestamps below are invented test values,not field observations"},
            "aggregate_counts_permitted": True, "allocation_counts": {"A": 2, "B": 2}, "participants": [], "slots": [], "transfers": []}
    patterns = [["verified"]*4, ["verified", "observed_not_met", "self_report_only", "missing_evidence"],
                ["verified", "verified", "unassessable", "not_committed"], ["verified", "observed_not_met", "observed_not_met", "missing_evidence"]]
    start = datetime(2026, 1, 1, 8, tzinfo=timezone.utc)
    for index in range(4):
        pid, arm = f"SYN-{index+1:02d}", "A" if index < 2 else "B"
        order = ["form-1", "form-2"] if index % 2 == 0 else ["form-2", "form-1"]
        data["participants"].append({"participant_id": pid, "assigned_arm": arm, "consent_status": "permitted", "form_order": order})
        for offset, status in enumerate(patterns[index]):
            cycle, number = offset//2+1, offset%2+1
            commitment = start+timedelta(days=(cycle-1)*7)
            deadline = commitment+timedelta(days=6)
            row = {"participant_id": pid, "cycle": cycle, "slot": number, "status": status,
                   "commitment_at": commitment.isoformat(), "deadline": deadline.isoformat(), "required_components": ["attempt", "evidence_link"],
                   "artifact": None, "ratings": {r: status for r in RATERS}, "adjudication_reason": ""}
            if status in {"verified", "observed_not_met"}:
                path = artifact_dir/f"{pid}-c{cycle}s{number}.json"
                write_json(path, {"data_kind": "synthetic", "purpose": "Fictional tool-check artifact,not student work", "participant_id": pid,
                                  "cycle": cycle, "slot": number, "action_started_at": (commitment+timedelta(minutes=number)).isoformat(), "action_completed_at": (commitment+timedelta(hours=number)).isoformat(),
                                  "completed_components": ["attempt", "evidence_link"] if status == "verified" else ["attempt"]})
                row["artifact"] = {"path": path.relative_to(output.parent).as_posix(), "sha256": sha256(path)}
            if status == "not_committed":
                row["commitment_at"] = None
            data["slots"].append(row)
        for point, form in zip(("pre", "post"), order):
            scores = [1, 1, 1, 1] if point == "pre" else [1, 2, 1, 1]
            data["transfers"].append({"participant_id": pid, "timepoint": point, "form_id": form, "unaided": True,
                                      "ratings": {r: scores[:] for r in RATERS}, "scores": scores[:], "adjudication_reason": ""})
    write_json(output, data)
    return data


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__)
    sub = parser.add_subparsers(dest="action", required=True)
    fixture = sub.add_parser("fixture")
    fixture.add_argument("--output", type=Path, required=True)
    for name in ("validate", "analyze"):
        command = sub.add_parser(name)
        command.add_argument("--input", type=Path, required=True)
        command.add_argument("--protocol", type=Path, default=DEFAULT_PROTOCOL)
        command.add_argument("--mode", choices=("synthetic", "real"), default="synthetic")
        if name == "analyze":
            command.add_argument("--output", type=Path, required=True)
    args = parser.parse_args(argv)
    try:
        if args.action == "fixture":
            data = build_fixture(args.output)
            print(json.dumps({"created": str(args.output.resolve()), "data_kind": "synthetic", "fictional_cases": len(data["participants"]), "slots": len(data["slots"])}))
            return 0
        data, protocol = read_json(args.input), read_json(args.protocol)
        if args.action == "validate":
            result = validate_dataset(data, args.input.parent, protocol, args.mode)
            print(json.dumps(result, ensure_ascii=False, indent=2))
            return 0 if result["valid"] else 2
        result = analyze_dataset(data, args.input.parent, protocol, args.mode)
        output = args.output.resolve()
        if output == args.input.resolve() or output == args.protocol.resolve() or output.is_relative_to(args.input.parent.resolve()):
            raise ValueError("analysis output must be outside raw input directory and cannot overwrite input/protocol")
        if output.exists():
            raise ValueError("analysis output exists; choose a new versioned output path")
        result["provenance"] = {"input_path": str(args.input.resolve()), "input_sha256": sha256(args.input),
                                "protocol_path": str(args.protocol.resolve()), "protocol_sha256": sha256(args.protocol),
                                "code_sha256": sha256(__file__), "python": sys.version.split()[0],
                                "run_at_utc": datetime.now(timezone.utc).isoformat()}
        write_json(output, result)
        print(json.dumps({"output": str(output), "data_kind": result["data_kind"], "empirical_effect_assessed": result["empirical_effect_assessed"],
                          "bootstrap_resamples": result["bootstrap"].get("resamples"), "field_feasibility_assessed": False}, indent=2))
        return 0
    except (OSError, ValueError, KeyError, TypeError) as exc:
        print(json.dumps({"status": "refused", "error": str(exc)}, ensure_ascii=False), file=sys.stderr)
        return 2


if __name__ == "__main__":
    raise SystemExit(main())
