# Running the nine-phase research workflow

Use this guide to execute the user-agreed workflow manually, by copying prompts, or from Python. The same workspace, phase contracts, and completion receipts serve all three modes. See [theme-agent-capabilities.md](./theme-agent-capabilities.md) for the competence library and scientific reasoning behind the phases.

## Standard locations

- `templates/research-workflow/`: shared, version-controlled phase specification and output templates.
- `scripts/research_workflow.py`: standard-library CLI and callable Python runner.
- `personal/capstone/research-workflow/`: default private project workspace, ignored by Git and excluded from the collective Quarto render.
- `.agents/skills/proyek-pamungkas/references/`: coordinator/orchestrator instructions.

Run commands from the repository root. Relative workspace arguments are relative to the current working directory. Custom workspaces must have equivalent privacy/render exclusions if used for personal data. All task paths in job JSON and provenance records are relative to the selected workspace; CI source paths are relative to the repository.

```text
personal/capstone/research-workflow/
  WORKFLOW.md
  workflow.json                  # configuration, active iteration, iteration budget
  workflow-spec.json             # editable project-local snapshot of the phase specification
  state.json                     # runner-managed task receipts and content fingerprints
  receipt.schema.json            # shared agent/manual completion contract
  input/
    perspective.md               # human-authored, provisional starting brief
  phases/
    01-initial-perspective/
      brief.md
    02-systematic-review/
      review-protocol.md
      search-log.csv
      screening.csv
      evidence-matrix.csv
      review.qmd
    03-fundamental-study/
      foundation-study.md
      learning-check.md
    08-final-paper/
      paper.qmd
      claim-evidence.csv
    09-presentation/
      slides.qmd
      rehearsal.md
  iterations/
    iteration-001/
      04-proposal/
        proposal.qmd
        evaluation-plan.json
      05-execution/
        execution-report.md
        run-records.json
      06-performance/
        performance.qmd
        metrics.csv
      07-decision/
        decision.md
        decision.json
    iteration-002/               # created only after revise/investigate
      ...
  runs/
    TIMESTAMP-UNIQUEID/
      prompt.md
      job.json
      receipt.json
      stdout.log                 # subprocess backend only
      stderr.log                 # subprocess backend only
      response.json              # Codex backend only
      before/                    # preexisting declared outputs before rerun
```

Every phase directory also contains:

```text
coordination/
  plan.md                        # coordinator output
  handoff.md                     # integration output
workers/
  theme-NN.md                    # one report per assigned theme
prompts/
  plan.md
  theme-NN.md
  integrate.md
sources/
data/raw/
data/processed/
code/
figures/
evidence/
```

Supporting worker assets use theme subfolders, for example `code/theme-04/analysis.ipynb` and `figures/theme-05/performance.svg`. Use stable study IDs such as `study-001` in evidence cards under `sources/theme-02/`. Preserve raw data. Versioned proposals/experiments use iteration directories; manuscript v0.1/v0.2/v1.0 records are separate and must be preserved when genuinely produced. The runner snapshots declared target files before reruns; workers must preserve versions of additional supporting assets themselves.

## Initialize and inspect

```powershell
python scripts/research_workflow.py init --max-iterations 3
python scripts/research_workflow.py status
```

Initialization refuses a nonempty workspace; it never overwrites existing work. An already initialized workspace is resumed with `status`, `prompt`, or `run`, not reinitialized. Fill `input/perspective.md` with the target readers, perceived problem, A → B, proposed action, alternatives, rationale, and uncertainty. Keep claims unsubstantiated unless supported by real observations. No name, NIM, model, credentials, or topic is invented during setup.

The working phase specification is the workspace's `workflow-spec.json`; edits change task fingerprints and invalidate earlier completion. `templates/research-workflow/workflow-spec.json` supplies defaults for new projects. Phase IDs and standard filenames are contracts used by the runner: customize assignment text and supporting assets without casually renaming these paths.

## Mode 1: manual human execution

For each phase, execute tasks in this order:

1. `plan`: read inputs and produce `coordination/plan.md`.
2. Each assigned `theme-NN`: perform the bounded work and write `workers/theme-NN.md` plus supporting evidence.
3. `integrate`: synthesize the phase's standard deliverables and `coordination/handoff.md`.

Record each completed task using the same receipt contract agents use. Save a receipt outside `runs/` (for example `input/manual-receipt.json`):

```json
{
  "status": "complete",
  "summary": "Describe the work actually performed.",
  "evidence": ["Source location or workspace-relative artifact path"],
  "checks": ["Actual check and its outcome"],
  "issues": []
}
```

```powershell
python scripts/research_workflow.py accept --phase 01 --task plan --receipt personal/capstone/research-workflow/input/manual-receipt.json
```

Repeat for the assigned workers, then `integrate`. Required tasks and outputs are listed in phase prompts and the specification. `accept` checks prerequisites, files, template markers, structured outputs, and receipt fields. Merely editing a file does not mark a phase complete. Use `needs_input` for missing evidence or decisions; it does not unlock dependents.

## Mode 2: prompt-driven execution

```powershell
python scripts/research_workflow.py prompt --phase 02 --task plan
python scripts/research_workflow.py prompt --phase 02 --task theme-02
python scripts/research_workflow.py prompt --phase 02 --task integrate
```

Copy the emitted prompt into the chosen agent/chat and supply the referenced files if that environment cannot access the workspace. Phase `prompts/` files are also prepared during initialization. The CLI builds current prompts dynamically, which is preferable after iteration or specification changes. Workers write the same files and return the same receipt, which can be recorded with `accept`. An agent without file access returns content for a human to save at the declared paths.

## Mode 3: agentic Python execution

The installed Codex CLI is the default backend; its flags were checked using local `codex exec --help`. The CLI must have usable authentication and the tools/access needed by the assignment. The runner neither installs credentials nor changes model defaults.

```powershell
# One task, one phase, or the complete bounded workflow:
python scripts/research_workflow.py run --phase 01 --task plan
python scripts/research_workflow.py run --phase 01
python scripts/research_workflow.py run

# Resume by repeating a run command; current completed tasks are skipped.
python scripts/research_workflow.py status
```

Codex runs with `workspace-write`, structured receipt output, and the repository as its working root. Scope is communicated in each prompt; it is not a separate per-phase operating-system sandbox. Existing tool, network, and approval constraints still apply. The runner does not publish, export, or push results. Calls are serial to avoid concurrent writes to the shared state; use one runner per workspace at a time. Each subprocess has a configurable timeout (`--timeout`, seconds, default 1200).

Python callable API, from the repository root:

```python
from scripts.research_workflow import Workflow

workflow = Workflow("personal/capstone/research-workflow")
result = workflow.run_phase("02", backend="codex")
# result = workflow.run(backend="codex")  # all phases and bounded revision cycles
```

To use a different agent framework, pass an actual Python callable:

```python
def my_agent(job):
    # Invoke your configured framework with job['prompt']; it reads inputs,
    # writes job['outputs'] under job['workspace'], and returns the receipt dict.
    return configured_framework.execute(job)

result = workflow.run_phase("02", worker=my_agent)
```

`configured_framework` is an integration point, not a bundled dependency. A callable must return the receipt only after its actual work completes.

Alternatively, an executable adapter reads one job JSON from stdin, writes the declared files, and emits exactly one receipt JSON on stdout. Send adapter diagnostics to stderr. Use an argv array, not a shell string:

```powershell
python scripts/research_workflow.py run --phase 02 --backend command --command-json '["python","path/to/your_adapter.py"]'
```

The job contains `schema_version`, `phase`, `task`, `iteration`, `repository`, `workspace`, `prompt`, `inputs`, `outputs`, and `receipt_schema`. The runner uses `shell=False`. Logs and raw job/prompt/receipt records remain private under `runs/`.

## Evaluation, decisions, and iteration

`evaluation-plan.json` requires nonempty hypotheses, baselines, metrics, acceptance criteria, data sources, procedure, resource limit, and failure conditions. Define these before execution. `run-records.json` contains a nonempty `runs` array; each entry has:

```json
{
  "command": "exact command actually executed",
  "timestamp": "actual timestamp",
  "exit_code": 0,
  "artifacts": ["workspace-relative path to actual output"],
  "data_kind": "real, simulation, or synthetic"
}
```

Preserve stdout/results in the referenced artifacts. A failed command can be recorded honestly; the performance report must distinguish implementation failure from a tested scientific hypothesis.

`decision.json` requires `decision`, `rationale`, and `evidence`. Revision/investigation additionally requires `next_phase` set to `02`, `03`, or `04`. `changes` records the proposed adjustments:

- `proceed`: permits Phases 8–9; it is not automatic proof of field effectiveness.
- `revise` or `investigate`: creates the next iteration and returns to the indicated phase. Returning to 02 or 03 reopens shared foundation tasks; previous declared outputs are snapshotted before rerun.
- `stop`: ends the run with evidence retained and no final success claim.

Manual/prompt mode creates a new iteration explicitly:

```powershell
python scripts/research_workflow.py next-iteration
```

Whole-workflow Python/CLI execution applies the decision automatically within `workflow.json`'s `max_iterations`. At the budget limit it returns `budget_reached`, retains results, and does not claim success. A human can inspect the evidence and explicitly edit the iteration budget if further work is justified.

Completion checks use input/output hashes, task dependencies, structured contracts, nonempty CSVs, missing template markers, and receipt evidence/checks. Changed upstream inputs invalidate downstream completion. These checks establish artifact/provenance consistency; they cannot independently prove citation truth, scientific validity, actual human verification, or personal learning. Inspect sources and actual run evidence.

Human tutoring, reflections, and rehearsal remain authentic human activities. The automated foundation and presentation phases can finish their preparatory artifacts while explicitly recording that human exercises are pending; this does not satisfy all final UAS personal-verification requirements by itself.

## Relationship to the existing capstone/export workflow

This workspace adds a nine-phase research mode alongside the existing `stage-1-draft-awal/`, `stage-2-draft-khusus/`, and `stage-3-final-result/` layout. It does not replace those scripts or silently mark their gates complete.

When preparing a UAS submission, reconcile the final paper/slides and real evidence with the legacy capstone files expected by `check_capstone.py` and `export_uas.py`. In particular, the existing exporter expects `stage-3-final-result/karya-final-v1.0.qmd`, `presentasi-taida.qmd`, and the capstone evidence/visual paths. Copy or adapt verified deliverables deliberately and preserve correct relative figure paths. Complete genuine evolution records, personal verification, and learning/reflection requirements before using the existing validation/export steps. Export is a separate action from running this research workflow.

## Validation of the implementation

```powershell
python -m unittest discover -s scripts/tests -p test_research_workflow.py
```

These tests use synthetic local fixtures and a real trivial arithmetic subprocess to exercise contracts, adapters, dependencies, retries, and iteration routing. They invoke no model and establish no research findings.
