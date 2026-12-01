"""Meaningful software checks using four fictional cases; no field observations."""
import copy
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SPEC = importlib.util.spec_from_file_location("pipeline", Path(__file__).with_name("pilot_pipeline.py"))
p = importlib.util.module_from_spec(SPEC)
SPEC.loader.exec_module(p)


class PipelineTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.addCleanup(self.temp.cleanup)
        self.root = Path(self.temp.name)
        self.raw = self.root / "raw" / "fixture.json"
        self.data = p.build_fixture(self.raw)
        self.protocol = p.read_json(p.DEFAULT_PROTOCOL)

    def validate(self, data=None):
        return p.validate_dataset(self.data if data is None else data, self.raw.parent, self.protocol)

    def analyze(self):
        return p.analyze_dataset(self.data, self.raw.parent, self.protocol)

    def assertInvalid(self, text):
        report = self.validate()
        self.assertFalse(report["valid"])
        self.assertIn(text, " ".join(report["errors"]))

    def edit_packet(self, mutate):
        ref = self.data["slots"][0]["artifact"]
        path = self.raw.parent / ref["path"]
        packet = p.read_json(path)
        mutate(packet)
        p.write_json(path, packet)
        ref["sha256"] = p.sha256(path)

    def remove_case(self, pid):
        for key in ("participants", "slots", "transfers"):
            self.data[key] = [r for r in self.data[key] if r["participant_id"] != pid]

    def test_fixture_and_primary_arithmetic_raw_immutable(self):
        before = p.sha256(self.raw)
        self.assertTrue(self.validate()["valid"])
        result = self.analyze()
        self.assertEqual((len(self.data["participants"]), len(self.data["slots"])), (4, 16))
        self.assertEqual([r["verified_action_proportion"] for r in result["participants"]], [1, .25, .5, .25])
        self.assertEqual(result["delta_verified_action_proportion"], .25)
        self.assertEqual(result["retained_unknown_status_delta_bounds"], [0, .5])
        self.assertFalse(result["empirical_effect_assessed"])
        self.assertFalse(result["field_feasibility"]["assessed"])
        self.assertEqual(before, p.sha256(self.raw))

    def test_bootstrap_reproducible_10000_participant_resamples(self):
        a, b = self.analyze()["bootstrap"], self.analyze()["bootstrap"]
        self.assertEqual(a, b)
        self.assertEqual((a["resamples"], a["seed"]), (10000, 20261201))
        self.assertEqual(a["interval"], [-.25, .75])

    def test_missing_statuses_preserved_not_behavior_zero(self):
        r = self.analyze()
        self.assertEqual(r["arms"]["A"]["statuses"]["missing_evidence"], 1)
        self.assertEqual(r["arms"]["A"]["ascertainment_retained"], 6/8)
        self.assertEqual(r["arms"]["B"]["unknown_action_mean_upper"], .625)
        self.assertIn("not evidence", r["interpretation"])

    def test_transfer_independent_and_missing_row_denominator(self):
        self.data["transfers"] = self.data["transfers"][:-1]
        r = self.analyze()
        self.assertEqual(r["transfer"]["B"]["expected_records"], 4)
        self.assertEqual(r["transfer"]["B"]["missing_records"], 1)
        self.assertEqual(r["transfer"]["B"]["missing_usable_post_scores"], 1)
        self.assertEqual(r["transfer"]["B"]["mean_paired_change"], 1)
        self.assertEqual(r["delta_verified_action_proportion"], .25)

    def test_unaided_missing_scores_excluded_not_zero(self):
        self.data["transfers"][0]["unaided"] = False
        self.data["transfers"][1]["scores"] = None
        r = self.analyze()["transfer"]["A"]
        self.assertEqual(r["pre"], [4])
        self.assertEqual(r["post"], [5])
        self.assertEqual(len(r["paired_changes"]), 1)

    def test_duplicate_participant_and_slot_refused(self):
        self.data["participants"].append(copy.deepcopy(self.data["participants"][0]))
        self.data["slots"].append(copy.deepcopy(self.data["slots"][0]))
        self.assertInvalid("duplicate")

    def test_cycle_and_scores_domain_refused(self):
        self.data["slots"][0]["cycle"] = True
        self.data["transfers"][0]["scores"] = [3, 1, 1, 1]
        self.assertInvalid("invalid cycle/slot range")
        self.assertIn("integer scores", " ".join(self.validate()["errors"]))

    def test_invalid_form_orders_refuse_without_crashing(self):
        for order in (None, [], ["form-1"], "bad"):
            self.data["participants"][0]["form_order"] = order
            self.assertInvalid("two-form order")

    def test_malformed_unhashable_schema_refused_without_crashing(self):
        self.data["slots"][0]["status"] = ["verified"]
        self.assertInvalid("malformed schema")
        self.data["slots"][0]["status"] = "verified"
        self.data["slots"][0]["participant_id"] = []
        self.assertInvalid("malformed schema")

    def test_verified_without_artifact_or_two_ratings_refused(self):
        self.data["slots"][0]["artifact"] = None
        self.data["slots"][0]["ratings"].pop("rater-2")
        self.assertInvalid("verified requires artifact and two ratings")

    def test_hash_tampering_refused(self):
        self.data["slots"][0]["artifact"]["sha256"] = "0"*64
        self.assertInvalid("hash mismatch")

    def test_artifact_identity_refused_even_with_matching_hash(self):
        self.edit_packet(lambda packet: packet.update(participant_id="someone-else"))
        self.assertInvalid("identity/data_kind mismatch")

    def test_late_action_refused_even_with_matching_hash(self):
        self.edit_packet(lambda packet: packet.update(action_completed_at="2026-02-01T00:00:00+00:00"))
        self.assertInvalid("outside commitment/deadline")

    def test_precommitment_start_refused(self):
        self.edit_packet(lambda packet: packet.update(action_started_at="2025-12-31T00:00:00+00:00"))
        self.assertInvalid("outside commitment/deadline")

    def test_completion_components_refused(self):
        self.edit_packet(lambda packet: packet.update(completed_components=["attempt"]))
        self.assertInvalid("lacks required completion")

    def test_path_escape_refused(self):
        self.data["slots"][0]["artifact"]["path"] = "../elsewhere.json"
        self.assertInvalid("escapes input directory")

    def test_withdrawal_aggregate_only_bounds_and_bootstrap_minimum(self):
        self.remove_case("SYN-04")
        self.assertTrue(self.validate()["valid"])
        r = self.analyze()
        self.assertEqual(r["arms"]["B"]["permitted_n"], 1)
        self.assertEqual(r["arms"]["B"]["mean_verified_action_proportion"], .5)
        self.assertFalse(r["bootstrap"]["computed"])
        self.assertEqual(r["withdrawal_sensitivity"]["arm_mean_bounds"]["B"], [.25, .75])
        self.assertNotIn("SYN-04", json.dumps(r))

    def test_deleted_individualized_roster_refused(self):
        self.data["participants"][3]["consent_status"] = "withdrawn_delete"
        self.assertInvalid("remove deleted individualized data")

    def test_aggregate_permission_absent_suppresses_withdrawal_bounds(self):
        self.remove_case("SYN-04")
        self.data["aggregate_counts_permitted"] = False
        self.assertInvalid("aggregate retention not permitted")
        self.data.pop("allocation_counts")
        self.assertTrue(self.validate()["valid"])
        self.assertFalse(self.analyze()["withdrawal_sensitivity"]["computed"])

    def test_counts_below_retained_refused(self):
        self.data["allocation_counts"]["A"] = 1
        self.assertInvalid("below permitted roster")

    def test_rater_disagreement_requires_recorded_adjudication(self):
        self.data["slots"][0]["ratings"]["rater-2"] = "observed_not_met"
        self.assertInvalid("adjudication reason")
        self.data["slots"][0]["adjudication_reason"] = "Fictional test adjudication after independent coding"
        self.assertTrue(self.validate()["valid"])
        r = self.analyze()["slot_rating_counts"]["A"]
        self.assertEqual((r["jointly_rated"], r["matched"]), (8, 7))

    def test_empty_roster_refused(self):
        self.data.update(participants=[], slots=[], transfers=[], allocation_counts={"A": 0, "B": 0})
        self.assertInvalid("empty participant roster")

    def test_real_readiness_refused_even_with_real_label(self):
        self.data["data_kind"] = "real"
        report = p.validate_dataset(self.data, self.raw.parent, self.protocol, mode="real")
        self.assertFalse(report["valid"])
        self.assertIn("field_execution is not ready", " ".join(report["errors"]))

    def test_cli_no_raw_overwrite_and_real_refusal(self):
        command = [sys.executable, str(Path(p.__file__)), "analyze", "--input", str(self.raw)]
        before = p.sha256(self.raw)
        raw_output = self.raw.parent / "result.json"
        run = subprocess.run(command + ["--output", str(raw_output)], capture_output=True, text=True)
        self.assertEqual(run.returncode, 2)
        self.assertFalse(raw_output.exists())
        output = self.root / "real-forbidden.json"
        run = subprocess.run(command + ["--output", str(output), "--mode", "real"], capture_output=True, text=True)
        self.assertEqual(run.returncode, 2)
        self.assertFalse(output.exists())
        self.assertEqual(before, p.sha256(self.raw))

    def test_fixture_refuses_overwrite(self):
        before = p.sha256(self.raw)
        with self.assertRaises(ValueError):
            p.build_fixture(self.raw)
        self.assertEqual(before, p.sha256(self.raw))


if __name__ == "__main__":
    unittest.main(verbosity=2)
