"""Contract tests with local synthetic fixtures; no model/API calls."""
import importlib.util
import json
from pathlib import Path
import subprocess
import sys
import tempfile
import unittest

SCRIPT = Path(__file__).resolve().parents[1] / "research_workflow.py"
spec = importlib.util.spec_from_file_location("research_workflow", SCRIPT)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)


def receipt(status="complete"):
    return {"status": status, "summary": "Local synthetic contract fixture only",
            "evidence": ["Local test fixture, not research evidence"],
            "checks": ["Fixture file creation checked"], "issues": []}


class WorkflowTests(unittest.TestCase):
    def setUp(self):
        self.temp = tempfile.TemporaryDirectory()
        self.workspace = (Path(self.temp.name) / "workspace").resolve()
        self.workflow = module.initialize(self.workspace, max_iterations=2)
        self.workflow.path("input/perspective.md").write_text(
            "Readers: students. Hypothesis: a different practice method might improve recall. "
            "This is a synthetic test brief; no real research is being conducted.\n", encoding="utf-8")

    def tearDown(self):
        self.temp.cleanup()

    def worker(self, job, revise=False):
        for relative in job["outputs"]:
            path = self.workflow.path(relative)
            path.parent.mkdir(parents=True, exist_ok=True)
            if path.name == "evaluation-plan.json":
                module.write_json(path, {k: ["synthetic test fixture"] for k in [
                    "hypotheses", "baselines", "metrics", "acceptance_criteria", "data_sources",
                    "procedure", "resource_limit", "failure_conditions"]})
            elif path.name == "run-records.json":
                artifact = path.parent / "evidence/calculation.txt"
                actual = subprocess.run([sys.executable, "-c", "print(2 + 2)"], capture_output=True, text=True, check=True)
                artifact.write_text(actual.stdout, encoding="utf-8")
                module.write_json(path, {"runs": [{"command": "python -c print(2+2)", "timestamp": module.stamp(),
                    "exit_code": 0, "artifacts": [artifact.relative_to(self.workspace).as_posix()], "data_kind": "synthetic"}]})
            elif path.name == "decision.json":
                module.write_json(path, {"decision": "revise" if revise and job["iteration"] == 1 else "proceed",
                    "rationale": "Synthetic routing fixture", "evidence": ["Synthetic tests"], "next_phase": "04", "changes": []})
            elif path.suffix == ".csv":
                header = (module.TEMPLATES / path.name).read_text(encoding="utf-8").strip()
                path.write_text(header + "\n" + ",".join(["synthetic"] * len(header.split(","))) + "\n", encoding="utf-8")
            else:
                path.write_text("# Local synthetic test fixture\n\n" +
                    "This verifies orchestration contracts and does not represent actual scientific evidence.\n" * 2,
                    encoding="utf-8")
        return receipt()

    def test_initialization_preserves_existing_workspace_and_paths(self):
        with self.assertRaises(ValueError):
            module.initialize(self.workspace)
        with self.assertRaises(ValueError):
            self.workflow.path("../outside.md")
        self.assertEqual(len(self.workflow.spec["phases"]), 9)
        self.assertTrue(self.workflow.path("phases/01-initial-perspective/prompts/theme-06.md").exists())

    def test_unfilled_brief_blocks_execution(self):
        self.workflow.path("input/perspective.md").write_text("[TODO]", encoding="utf-8")
        with self.assertRaisesRegex(ValueError, "perspective"):
            self.workflow.execute("01", "plan", worker=self.worker)

    def test_dependency_and_empty_output_rejection(self):
        with self.assertRaisesRegex(ValueError, "Phase 01"):
            self.workflow.execute("02", "plan", worker=self.worker)
        result = self.workflow.execute("01", "plan", worker=lambda job: receipt())
        self.assertEqual(result["status"], "failed")
        self.assertFalse(self.workflow.completed("01", "plan"))

    def test_resume_and_stale_upstream_detection(self):
        self.workflow.run_phase("01", worker=self.worker)
        self.workflow.run_phase("02", worker=self.worker)
        result = self.workflow.run_phase("02", worker=lambda _: self.fail("completed tasks must resume without execution"))
        self.assertEqual(result["status"], "complete")
        brief = self.workflow.path("input/perspective.md")
        brief.write_text(brief.read_text(encoding="utf-8") + "Changed hypothesis.\n", encoding="utf-8")
        self.assertFalse(self.workflow.phase_complete("01"))
        self.assertFalse(self.workflow.phase_complete("02"))

    def test_manual_receipt_uses_same_contract(self):
        job = {"outputs": self.workflow.task("01", "plan")["outputs"]}
        self.worker(job)
        external = Path(self.temp.name) / "receipt.json"
        module.write_json(external, receipt())
        result = self.workflow.execute("01", "plan", receipt_file=external)
        self.assertEqual(result["status"], "complete")
        self.assertTrue(self.workflow.completed("01", "plan"))

    def test_agent_failure_and_needs_input_are_recorded(self):
        def broken(job):
            raise RuntimeError("fixture backend failure")
        self.assertEqual(self.workflow.execute("01", "plan", worker=broken)["status"], "failed")
        result = self.workflow.execute("01", "plan", worker=lambda job: receipt("needs_input"))
        self.assertEqual(result["status"], "needs_input")
        self.assertFalse(self.workflow.completed("01", "plan"))

    def test_bounded_revision_cycle_and_final_synthesis(self):
        result = self.workflow.run(worker=lambda job: self.worker(job, revise=True))
        self.assertEqual(result["status"], "complete")
        self.assertEqual(self.workflow.manifest["current_iteration"], 2)
        self.assertTrue(self.workflow.path("iterations/iteration-001/07-decision/decision.json").exists())
        self.assertTrue(self.workflow.path("iterations/iteration-002/07-decision/decision.json").exists())
        self.assertTrue(self.workflow.phase_complete("09"))
        self.assertIn("iterations/iteration-001/06-performance/performance.qmd", self.workflow.input_files("08", "integrate"))
        with self.assertRaisesRegex(ValueError, "requires revise"):
            self.workflow.new_iteration()

    def test_budget_stop_does_not_claim_success(self):
        self.workflow.manifest["max_iterations"] = 1
        self.workflow.save()
        result = self.workflow.run(worker=lambda job: self.worker(job, revise=True))
        self.assertEqual(result["status"], "budget_reached")
        self.assertFalse(self.workflow.phase_complete("08"))
        with self.assertRaisesRegex(ValueError, "proceed"):
            self.workflow.execute("08", "plan", worker=self.worker)

    def test_command_adapter_receives_job_on_stdin(self):
        adapter = Path(self.temp.name) / "adapter.py"
        adapter.write_text(
            "import json,sys\nfrom pathlib import Path\nj=json.load(sys.stdin)\n"
            "for p in j['outputs']:\n"
            " Path(j['workspace'],p).write_text('Synthetic adapter contract test. '*8,encoding='utf-8')\n"
            "print(json.dumps(dict(status='complete',summary='fixture',evidence=['fixture'],checks=['written'],issues=[])))\n",
            encoding="utf-8")
        result = self.workflow.execute("01", "plan", backend="command", command=[sys.executable, str(adapter)])
        self.assertEqual(result["status"], "complete")

    def test_changed_output_invalidates_receipt(self):
        self.workflow.run_phase("01", worker=self.worker)
        output = self.workflow.path(self.workflow.outputs("01")[0])
        output.write_text("Changed after completion\n", encoding="utf-8")
        self.assertFalse(self.workflow.phase_complete("01"))

    def test_investigation_reopens_review_and_preserves_old_outputs(self):
        for phase in ["01", "02", "03", "04", "05", "06", "07"]:
            self.workflow.run_phase(phase, worker=lambda job: self.worker(job, revise=True))
        decision = self.workflow.path(self.workflow.directory("07") + "/decision.json")
        # Re-record changed decision through the normal task contract.
        def investigate(job):
            self.worker(job, revise=True)
            value = module.read_json(decision)
            value.update(decision="investigate", next_phase="02")
            module.write_json(decision, value)
            return receipt()
        self.workflow.execute("07", "integrate", worker=investigate)
        self.workflow.new_iteration()
        self.assertFalse(self.workflow.phase_complete("02"))
        self.assertFalse(self.workflow.phase_complete("03"))
        self.workflow.run_phase("02", worker=self.worker)
        archives = list(self.workspace.glob("runs/*/before/phases/02-systematic-review/review.qmd"))
        self.assertTrue(archives)

    def test_structured_template_and_changed_input_rejected(self):
        errors = self.workflow.artifact_errors([self.workflow.directory("04") + "/evaluation-plan.json"])
        self.assertTrue(errors)
        def mutate(job):
            self.worker(job)
            self.workflow.path("input/perspective.md").write_text("Input changed during execution", encoding="utf-8")
            return receipt()
        result = self.workflow.execute("01", "plan", worker=mutate)
        self.assertEqual(result["status"], "failed")
        self.assertIn("Inputs changed while task was running", result["issues"])


if __name__ == "__main__":
    unittest.main()
