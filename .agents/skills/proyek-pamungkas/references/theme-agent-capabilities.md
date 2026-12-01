# Theme-agent capabilities and invocation prompts

This reference preserves the user-agreed research workflow and the six-theme competence study for orchestrators, phase coordinators, and workers. Read the relevant theme's source artifacts before assigning work. Paths in prose and code are repository-relative; linked sources resolve from this reference.

Contents: [workflow](#nine-phase-workflow), [coordination](#coordination-and-worker-contract), [theme prompts](#six-theme-competence-library), [production extensions](#additional-production-prompts), [final outputs](#final-paper-and-slides).

## Scope and source precedence

- The user's initial specification was `pribadi/uas_copy.qmd`; the nine-phase workflow below was subsequently developed and accepted in conversation. The private file may not exist in another checkout: this reference preserves its relevant output requirements without copying personal material.
- Consult `docs/uas.qmd` and `docs/individual-capstone.qmd` for repository UAS requirements. Preserve the user's explicit workflow choices when reconciling local guidance.
- The six themes contain knowledge (`K`), procedures (`S`), prompts (`P`), and examples (`C`). They are a competence library, not proof that six autonomous agents are already installed or running.
- The 12 invocations below are adaptations of existing prompts, not verbatim replacements. The four production extensions are proposed task templates, not existing CI prompt IDs or implemented software.
- CI prompt files reviewed for this reference have draft status and incomplete empirical testing/review records. Check their current status when using them; evaluate actual outputs.
- For standard directories, filenames, manual/prompt operation, and the implemented Python runner, read [research-workflow.md](./research-workflow.md). The separate `scripts/research_workflow.py` implements orchestration; the existing capstone stage checker, exporter, and `stage2_orchestrator.py` retain their original layouts and responsibilities.

## Nine-phase workflow

**Perspective brief → systematic review → fundamental study → proposal → execution → performance report → decision/revision → final paper → slides.**

| Phase | Coordination function | Worker functions | Main output |
|---|---|---|---|
| 1. Frame the initial perspective | Organize the brief; separate beliefs, assumptions, and unknowns. | Clarify readers, their problems, A → B, proposed actions, alternatives, and the author's rationale. | Hypothesis brief |
| 2. Conduct the systematic review | Establish protocol; coordinate search, screening, extraction, appraisal, and synthesis. | Identify solutions, reported performance, evidence strength, limitations, and opportunities. | Review paper and evidence records |
| 3. Study a fundamental subject | Select a foundation consequential to a design decision; define learning questions. | Explain mechanisms and assumptions using verified references; tutor and check human understanding. | Foundation study and design implications |
| 4. Develop the proposal | Integrate the brief, review, and foundation study into a testable design. | Specify revised actions, mechanism, hypotheses, baselines, metrics, thresholds, resources, and risks. | Versioned proposal report |
| 5. Execute the proposal | Coordinate implementation and experiments; record deviations. | Build, test, run, collect data, and preserve execution evidence. | Implementation, logs, and actual results |
| 6. Evaluate performance | Check whether the evidence adequately tests the proposal. | Calculate metrics, compare baselines/literature, assess uncertainty, and diagnose failure modes. | Reproducible performance report |
| 7. Rethink and decide | Integrate evidence for the user's decision to proceed, revise, investigate, or stop. | Challenge assumptions; distinguish idea failure, implementation failure, and inconclusive evaluation. | Decision record and revision brief |
| 8. Synthesize the final paper | Establish a coherent argument and check claim–evidence traceability. | Integrate review, foundations, methods, iterations, findings, limitations, and recommendations. | Final five-section paper, HTML and PDF |
| 9. Produce the presentation | Select the central message; enforce five UAS slides and five-minute duration. | Prepare visuals, speaking cues, questions, and rehearsal support. | TAIDA slides, HTML Reveal.js and PDF |

The initial brief contains target readers and their context; perceived problems and desired change; proposed actions and causal rationale; alternatives including current practice; perceived advantages and criteria; uncertainties and evidence that could change the author's view. These are starting hypotheses, not established facts.

Phase 7 normally loops to Phase 4. Missing literature or conceptual understanding can route work back to Phase 2 or 3. Define what counts as promising before experiments. Record revised objectives or thresholds prospectively for the next iteration, rather than retrospectively declaring success. Preserve negative findings and previous versions. Agree a practical iteration/resource bound when launching execution; reaching it calls for a documented decision, not an invented positive result.

Review recommendations are distinct from demonstrated findings. Proposed innovation remains hypothetical until tested. Performance comparisons retain context, datasets, baselines, units, metrics, study design, and uncertainty; do not pool or rank incompatible results without justification. Five verified papers is a UAS minimum, not a stopping rule for systematic searching.

## Coordination and worker contract

Phases describe when work happens; themes describe expertise. One worker may support several phases, and one phase may need several themes. Parallelize independent assignments only when delegation is authorized and available. Keep dependent extraction, analysis, and synthesis in order. An agent's completion message alone is not verification of its claims.

Suggested coordinator invocation:

```text
Coordinate Phase [NUMBER/NAME], iteration [VERSION].
Read this reference and the relevant CI source artifacts.
Inputs: [FILES]. Required output: [DELIVERABLE/PATH].
Decompose the phase into bounded assignments with explicit inputs,
dependencies, outputs, and acceptance checks. Invoke the relevant theme
competences. Reconcile conflicting findings against source evidence.
Integrate the deliverables; report missing evidence and unresolved decisions.
Return the phase output, checks actually performed, and recommended handoff
or return to an earlier phase. Preserve the user's decision authority.
```

Common worker invocation envelope:

```text
Work as the [THEME] worker for Phase [NUMBER], iteration [VERSION].
Read the specified CI knowledge, skill, and prompt files before working.
Inputs: [FILES]. Task: [ASSIGNMENT]. Output destination: [PATH].
Separate source findings, the author's original assumptions, your
interpretations, and new hypotheses. Link substantive claims to source
locations or actual execution results. Identify missing inputs explicitly.
Return:
1. Requested deliverable.
2. Evidence and sources used.
3. Checks performed and their actual results.
4. Uncertainties, unresolved issues, and recommended handoff.
Report only completed work. Preserve previous versions.
```

Each handoff should identify phase/iteration, input versions, CI artifacts actually read, output paths, claim/source or run references, checks, limitations, and the next assignment. Keep project-specific records and data in the private workspace designated by the user; the existing capstone tooling defaults to `personal/capstone/`. This shared reference contains generic instructions only.

## Six-theme competence library

Resolve the supporting K/S IDs through [artifact-map.md](./artifact-map.md), which lists their exact paths. Its older six-chapter summary is not the final-paper structure: use the five sections specified below.

### Theme 01 — Learning and conceptual understanding

Capabilities: guided conceptual study, misconception diagnosis, retrieval and transfer exercises, confidence calibration, and gradually reduced AI assistance.

Best phases: **3, 7**, and rehearsal for **9**.

**[P-L01 — Socratic AI Tutor](../../../../topics/01-ai-learning/03-ai-prompts/01-03-01-p-l01.qmd)**; support: `K-L01`, `S-L01`.

```text
Using P-L01, tutor me on [fundamental subject] because it underpins
[solution mechanism]. Start from my explanation in [file]. Examine
assumptions and ask one focused question per turn. Follow the initial
three-turn restriction on complete answers. End with my own explanation
and a new transfer problem.
```

**[P-L02 — Understanding and Misconception Examiner](../../../../topics/01-ai-learning/03-ai-prompts/01-03-02-p-l02.qmd)**; support: `K-L02`, `S-L02`.

```text
Using P-L02, examine my explanation of [concept] against [verified
reference]. Diagnose accurate, incomplete, and mistaken reasoning.
Give three questions covering boundary conditions, error diagnosis, and
transfer, without answers. Wait for my responses and confidence scores
before evaluating them.
```

These are interactive learning assignments. A worker can prepare a foundation study, but cannot demonstrate human mastery or author personal learning reflections on the user's behalf.

### Theme 02 — Literature research

Capabilities: structured search and source verification (`K-R02`), critical reading, located evidence extraction, concept-centric synthesis, and candidate gap identification.

Best phases: **2, 3, 6, 7**.

**[P-R01 — Critical Paper Reader](../../../../topics/02-literature-research/03-ai-prompts/02-03-01-p-r01.qmd)**; support: `K-R01`, `S-R01`.

```text
Using P-R01, extract a structured evidence card from [paper text] for
[research question]. Record the solution, mechanism, study design,
dataset/sample, baseline, metrics, reported performance, limitations,
and recommendations. Give section/table/page locations. Distinguish
demonstrated findings from future work and reviewer interpretation.
Identify insufficient text rather than reconstructing missing content.
```

**[P-R02 — Literature Comparison and Synthesis](../../../../topics/02-literature-research/03-ai-prompts/02-03-02-p-r02.qmd)**; support: `K-R02`, `S-R02`.

```text
Using P-R02, synthesize [verified evidence cards] across solution
mechanisms, performance, contexts, and limitations. Identify agreements,
contradictions, and candidate gaps. Explain which performance comparisons
are defensible. Derive implications for the original solution,
distinguishing supported adaptations from untested innovation hypotheses.
Use only the supplied sources.
```

For reviews larger than the prompt's example batches of 3–5 cards, maintain a complete extraction table and an explicit cross-batch synthesis. Finding an unaddressed topic in a small supplied set alone does not establish a gap across the whole field.

### Theme 03 — Academic writing and argument

Capabilities: question refinement, argument and evidence mapping, counterarguments, coherence, citation integrity, and revision tracking.

Best phases: **2, 4, 6, 8**.

**[P-W01 — Academic Outline Coach](../../../../topics/03-academic-writing/03-ai-prompts/03-03-01-p-w01.qmd)**; support: `K-W01`, `S-W01`.

```text
Using P-W01, design an argumentative outline for [document type].
Use [brief and evidence files]. Map planned claims to reasons, evidence,
assumptions, and counterarguments. Offer two organizational options
compatible with the required document structure. Mark evidence gaps.
```

**[P-W02 — Critical Writing Reviewer](../../../../topics/03-academic-writing/03-ai-prompts/03-03-02-p-w02.qmd)**; support: `K-W02`, `S-W02`.

```text
Using P-W02, audit [draft] against [outline and evidence records].
Identify unsupported claims, logical gaps, overstatement, coherence
problems, and citation mismatches. Return numbered findings with precise
locations and revision directions. Check that recommendations follow
from actual results.
```

The source prompts produce outlines and diagnostic feedback, not full manuscripts. Use the separately identified report-integration extension for authorized drafting; retain source attribution, human decisions, and authentic personal reflection.

### Theme 04 — Coding, implementation, and data

Capabilities: notebook construction, modular programming, debugging, meaningful tests, five-pillar data validation, reproducibility, and interpretation audits.

Best phases: **5, 6**, supporting **2, 4**.

**[P-C01 — Coding Tutor and Debugging Assistant](../../../../topics/04-coding-data/03-ai-prompts/04-03-01-p-c01.qmd)**; support: `K-C01`, `S-C01`.

```text
Using P-C01, diagnose [minimal code example] with [actual error/output],
[expected output], and [my hypothesis]. Explain the root cause before
proposing a minimal correction. Supply tests for normal, boundary, and
invalid inputs, followed by a comprehension check.
```

**[P-C02 — Data Analysis and Result Verification](../../../../topics/04-coding-data/03-ai-prompts/04-03-02-p-c02.qmd)**; support: `K-C02`, `S-C02`.

```text
Using P-C02, audit [analysis code, cleaning log, and actual outputs].
Check schema, missing values, duplicates, domain ranges, and category
consistency. Examine calculations, baseline comparisons, and
interpretation against study design. Provide executable checks for
unresolved questions. Never invent results.
```

P-C01 is a debugging tutor. The implementation-and-experiment extension supplies an autonomous execution assignment within the available tools and authorized scope. Do not report generated code as executed evidence. Label synthetic-data demonstrations and avoid treating them as field validation.

### Theme 05 — Visualization and presentation

Capabilities: visual encoding selection, reproducible graphics, mechanism communication, accessible captions, TAIDA storyboards, and rehearsal support.

Best phases: **2, 4, 6, 8, 9**.

**[P-V01 — Scientific Visual Designer](../../../../topics/05-visualization-presentation/03-ai-prompts/05-03-01-p-v01.qmd)**; support: `K-V01`, `S-V01`.

```text
Using P-V01, design a visual supporting [specific claim] from [verified
table or concept evidence]. Produce a Visual Knowledge Specification,
appropriate diagram/chart code, caption, alt text, and source attribution.
Preserve units, sample sizes, uncertainty, and relevant limitations.
Identify missing information rather than inventing values.
```

**[P-V02 — Academic Presentation Coach](../../../../topics/05-visualization-presentation/03-ai-prompts/05-03-02-p-v02.qmd)**; support: `K-V02`, `S-V02`.

```text
Using P-V02, convert [final paper and verified results] into exactly five
UAS slides: target/problem; concepts/literature gap; solution/evidence/
trade-offs; Triune evolution and human corrections; action/limitations/
next steps. Provide evidence-based titles, visual suggestions, three
speaking cues per slide, timing totaling at most 300 seconds, and three
critical audience questions. Use no unsupported claims or numbers.
```

The source prompt permits 5–6 slides; the agreed UAS specification calls for exactly five core slides. Actual delivery time and comprehension require human rehearsal; estimated timings are not evidence of a completed rehearsal.

### Theme 06 — Problem solving and decisions

Capabilities: problem framing, root-cause hypotheses, stakeholder needs, genuine alternatives, weighted comparison, sensitivity analysis, and premortem risk analysis.

Best phases: **1, 4, 7**.

**[P-P01 — Problem Framing and Root Cause Analyst](../../../../topics/06-academic-problem-solving/03-ai-prompts/06-03-01-p-p01.qmd)**; support: `K-P01`, `S-P01`.

```text
Using P-P01, examine [initial brief and available observations]. Separate
supplied evidence, opinions, and hypotheses. Detect whether the problem
statement presupposes the favored solution. Develop tentative root-cause
explanations and two alternative framings of A → B. Identify verification
questions. Where observations are absent, keep causes hypothetical.
Do not jump from problem diagnosis to proposing technology.
```

**[P-P02 — Solution Critic and Decision Support](../../../../topics/06-academic-problem-solving/03-ai-prompts/06-03-02-p-p02.qmd)**; support: `K-P02`, `S-P02`.

```text
Using P-P02, challenge [proposal] against [genuine alternatives],
[human-selected criteria/weights], and [available evidence]. Identify
weak assumptions, scoring bias, and trade-offs. Propose sensitivity
tests and three realistic failure scenarios with mitigations. Present
evidence for retaining, revising, or abandoning the approach without
choosing weights on the user's behalf. Verify scores computationally.
```

## Additional production prompts

These extensions cover work beyond the narrower coaching/auditing scope of the existing 12 prompts. They have no existing CI IDs and are not installed executable workers.

### E-SEARCH — Systematic search and screening worker

```text
Using K-R02, define and execute the agreed search protocol for [questions]
within available access. Specify scope, queries, eligibility criteria,
extraction fields, and a justified study-quality assessment approach.
Preserve exact queries, databases, dates, retrieved records, duplicate
handling, and screening decisions with exclusion reasons. Verify source
metadata and text before extraction with P-R01. Report inaccessible
sources and search limitations. Never present a planned search as run.
```

### E-PROPOSAL — Proposal design worker

```text
Integrate [original brief], [review findings], and [fundamental study]
into a revised solution proposal. Trace each design change to evidence
or an explicit hypothesis. Explain proposed actions and mechanisms,
alternatives and trade-offs, and candidate innovation. Specify baselines,
metrics, acceptance thresholds, experiments, data requirements, resources,
risks, and failure conditions. Treat expected superiority as untested.
```

### E-EXECUTE — Implementation and experiment worker

```text
Execute [versioned proposal] using K-C01/02 and S-C01/02 within the
authorized scope. Preserve code, configuration, environment details,
data provenance, tests, actual outputs, and deviations from the plan.
Separate software correctness checks from tests of the research
hypothesis. Distinguish real observations, simulations, and synthetic
demonstrations. Report failures and unexecuted steps explicitly.
```

### E-INTEGRATE — Report integration worker

```text
Integrate [specified evidence files] into [review/proposal/performance
report/final paper] using [required structure and agreed outline].
Preserve source attribution, distinguish hypotheses from observations,
retain consequential negative results, and flag unsupported conclusions.
For a performance report, compare results with the proposal's original
metrics and thresholds. For the final paper, connect the reader problem,
existing knowledge, contribution, and observed results in one argument.
Record AI assistance honestly; leave personal reflections to the author.
```

## Final paper and slides

The final paper synthesizes and rewrites the accumulated material into five sections:

1. **Introduction:** readers, verified problem, A → B, question, proposed action.
2. **Literature Review and Conceptual Foundations:** review, alternatives, performance evidence, fundamental mechanisms, and gap.
3. **Methods:** review method, solution design, implementation, evaluation, and consequential changes between iterations.
4. **Results and Discussion:** actual performance, baselines and literature comparisons, unsuccessful attempts, uncertainty, limitations, and risks.
5. **Conclusions and Recommendations:** supported findings, actionable implementation steps, and further work.

The five UAS slides cover: (1) Target & Attention; (2) Interest through foundations and literature; (3) Desire through solution, evidence, and trade-offs; (4) Triune evolution and real human corrections; (5) Action, honest limitations, and next steps. Preserve authentic v0.1 → v0.2 → v1.0 development records; do not confuse manuscript versions with experiment iteration numbers or manufacture corrections for the evolution slide.

Keep the traceability chain: **reader need → research question → verified source or run → comparison → recommendation or innovation hypothesis**. Check numbers and conclusions across paper, figures, and slides. Retain supporting review records and iteration logs locally. Final submission goes to `portfolio/UAS/` in the student's weekly portal, with paper/slides in HTML and PDF and team evidence on pages 01–04; follow the existing skill's validation/export instructions when submission is actually requested.
