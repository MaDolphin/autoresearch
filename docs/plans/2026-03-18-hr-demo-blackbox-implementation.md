# HR Demo Blackbox Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Add the minimum framework capabilities needed to run a repeatable HR-backed blackbox demo that goes from user goal to proposal, multi-direction experiments, validation, and final report.

**Architecture:** Extend the current CLI MVP with a deterministic demo execution layer instead of relying on live agents for experiment execution. Keep planning adapter-aware, execute one primary path and two secondary paths through structured experiment records, add explicit validation outputs, and synthesize all results into one report.

**Tech Stack:** Python 3.12, Typer CLI, pytest, Pydantic protocol models, YAML-backed workspace storage, adapter-aware planning, Markdown report generation.

---

### Task 1: Add validation protocol models

**Files:**
- Create: `hr_autoresearch/protocols/validation.py`
- Modify: `hr_autoresearch/protocols/__init__.py`
- Create: `tests/protocols/test_validation_models.py`

**Step 1: Write the failing test**

Add tests for a small validation schema, for example:

```python
from hr_autoresearch.protocols.validation import ValidationCheck, ValidationReport


def test_validation_report_round_trip():
    report = ValidationReport(
        target_id="exp-1",
        level="result",
        verdict="supported",
        checks=[
            ValidationCheck(name="counts_match", passed=True, details="ok"),
        ],
    )
    payload = report.model_dump()
    restored = ValidationReport.model_validate(payload)
    assert restored.verdict == "supported"
    assert restored.checks[0].name == "counts_match"
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/protocols/test_validation_models.py -v`
Expected: FAIL because validation models do not exist yet

**Step 3: Write minimal implementation**

- Add `ValidationCheck`
- Add `ValidationReport`
- Export them from `hr_autoresearch.protocols`

**Step 4: Run test to verify it passes**

Run: `pytest tests/protocols/test_validation_models.py -v`
Expected: PASS

**Step 5: Commit**

```bash
git add hr_autoresearch/protocols/validation.py hr_autoresearch/protocols/__init__.py tests/protocols/test_validation_models.py
git commit -m "feat: add validation protocol models"
```

### Task 2: Add deterministic experiment execution model for demo paths

**Files:**
- Create: `hr_autoresearch/orchestration/demo_executor.py`
- Create: `tests/orchestration/test_demo_executor.py`
- Modify: `hr_autoresearch/orchestration/__init__.py`

**Step 1: Write the failing test**

Add a test that executes known demo paths and returns structured experiment outputs.

```python
def test_demo_executor_returns_primary_and_secondary_results(tmp_path):
    ...
    results = execute_demo_paths(goal="...", profile=profile, adapter=adapter)
    path_ids = {result.path_id for result in results}
    assert "jd_pbc_alignment" in path_ids
    assert "skill_overlap" in path_ids
    assert "org_network" in path_ids
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/orchestration/test_demo_executor.py -v`
Expected: FAIL because demo executor does not exist yet

**Step 3: Write minimal implementation**

- Add deterministic path execution helpers
- Produce one result per path
- Allow partial/exploratory results for unsupported paths

**Step 4: Run test to verify it passes**

Run: `pytest tests/orchestration/test_demo_executor.py -v`
Expected: PASS

**Step 5: Commit**

```bash
git add hr_autoresearch/orchestration/demo_executor.py hr_autoresearch/orchestration/__init__.py tests/orchestration/test_demo_executor.py
git commit -m "feat: add deterministic demo executor"
```

### Task 3: Add explicit validation generation for experiment results

**Files:**
- Create: `hr_autoresearch/orchestration/validator.py`
- Create: `tests/orchestration/test_validator.py`

**Step 1: Write the failing test**

Add a test that converts experiment outputs into validation reports.

```python
def test_validate_demo_results_returns_supported_or_partial_verdicts():
    ...
    reports = validate_demo_results(results)
    assert reports
    assert all(report.verdict for report in reports)
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/orchestration/test_validator.py -v`
Expected: FAIL because validator does not exist yet

**Step 3: Write minimal implementation**

- Add deterministic framework/result/research validation checks
- Return `ValidationReport` objects
- Keep checks simple and traceable

**Step 4: Run test to verify it passes**

Run: `pytest tests/orchestration/test_validator.py -v`
Expected: PASS

**Step 5: Commit**

```bash
git add hr_autoresearch/orchestration/validator.py tests/orchestration/test_validator.py
git commit -m "feat: add deterministic validation reports"
```

### Task 4: Persist experiment and validation outputs in the workspace

**Files:**
- Modify: `hr_autoresearch/core/paths.py`
- Modify: `hr_autoresearch/orchestration/runner.py`
- Create: `tests/orchestration/test_runner_persistence.py`

**Step 1: Write the failing test**

Add a test asserting that demo runs write experiment and validation files to workspace directories.

```python
def test_demo_run_persists_experiments_and_validations(tmp_path):
    ...
    assert any(paths.experiments.iterdir())
    assert any((paths.root / "validations").iterdir())
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/orchestration/test_runner_persistence.py -v`
Expected: FAIL because validations directory and persistence are missing

**Step 3: Write minimal implementation**

- Add `validations/` path support
- Write experiment result files
- Write validation result files
- Keep filenames deterministic where practical

**Step 4: Run test to verify it passes**

Run: `pytest tests/orchestration/test_runner_persistence.py -v`
Expected: PASS

**Step 5: Commit**

```bash
git add hr_autoresearch/core/paths.py hr_autoresearch/orchestration/runner.py tests/orchestration/test_runner_persistence.py
git commit -m "feat: persist experiment and validation outputs"
```

### Task 5: Upgrade `run` to execute the blackbox demo loop

**Files:**
- Modify: `hr_autoresearch/cli/commands/run.py`
- Modify: `hr_autoresearch/orchestration/synthesizer.py`
- Create: `tests/cli/test_run_demo_flow.py`

**Step 1: Write the failing test**

Add an end-to-end CLI test that expects `run` to create a plan, experiments, validations, and a report.

```python
def test_run_command_executes_demo_flow(tmp_path):
    ...
    result = runner.invoke(app, [...])
    assert result.exit_code == 0
    assert list((workspace / "plans").glob("*.yaml"))
    assert list((workspace / "experiments").glob("*.yaml"))
    assert list((workspace / "validations").glob("*.yaml"))
    assert list((workspace / "reports").glob("*.md"))
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/cli/test_run_demo_flow.py -v`
Expected: FAIL because `run` does not yet perform the full demo loop

**Step 3: Write minimal implementation**

- Make `run` call plan creation
- Execute demo paths
- Validate demo results
- Synthesize report from plan + experiment + validation outputs
- Write all outputs to workspace

**Step 4: Run test to verify it passes**

Run: `pytest tests/cli/test_run_demo_flow.py -v`
Expected: PASS

**Step 5: Commit**

```bash
git add hr_autoresearch/cli/commands/run.py hr_autoresearch/orchestration/synthesizer.py tests/cli/test_run_demo_flow.py
git commit -m "feat: run blackbox demo end to end"
```

### Task 6: Make the planner prefer one primary and two secondary paths for HR demo runs

**Files:**
- Modify: `hr_autoresearch/domains/hr/adapter.py`
- Modify: `tests/domains/hr/test_hr_adapter_paths.py`
- Modify: `tests/orchestration/test_adapter_aware_planner.py`

**Step 1: Write the failing test**

Add assertions that the HR adapter proposes the three demo paths with stable priority ordering.

```python
def test_hr_adapter_proposes_demo_primary_and_secondary_paths(...):
    paths = adapter.propose_paths(...)
    assert [p.path_id for p in paths[:3]] == [
        "jd_pbc_alignment",
        "skill_overlap",
        "org_network",
    ]
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/domains/hr/test_hr_adapter_paths.py tests/orchestration/test_adapter_aware_planner.py -v`
Expected: FAIL if ordering or path hints are not stable enough

**Step 3: Write minimal implementation**

- Stabilize path ordering for demo-friendly planning
- Keep adapter generic enough to remain framework-compatible

**Step 4: Run test to verify it passes**

Run: `pytest tests/domains/hr/test_hr_adapter_paths.py tests/orchestration/test_adapter_aware_planner.py -v`
Expected: PASS

**Step 5: Commit**

```bash
git add hr_autoresearch/domains/hr/adapter.py tests/domains/hr/test_hr_adapter_paths.py tests/orchestration/test_adapter_aware_planner.py
git commit -m "refactor: stabilize hr demo path ordering"
```

### Task 7: Expand report rendering to show proposal, experiments, validation, and conclusions

**Files:**
- Modify: `hr_autoresearch/reports/templates.py`
- Modify: `hr_autoresearch/reports/writer.py`
- Create: `tests/reports/test_demo_report_rendering.py`

**Step 1: Write the failing test**

Add a report test asserting that demo reports include sections for plan summary, experiments, validation, and next steps.

```python
def test_demo_report_includes_validation_sections():
    markdown = render_report(...)
    assert "## Plan Summary" in markdown
    assert "## Experiments" in markdown
    assert "## Validation" in markdown
    assert "## Next Steps" in markdown
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/reports/test_demo_report_rendering.py -v`
Expected: FAIL because current report template is too thin

**Step 3: Write minimal implementation**

- Expand report template to include plan, experiment, and validation summaries
- Preserve compatibility with simpler reports where possible

**Step 4: Run test to verify it passes**

Run: `pytest tests/reports/test_demo_report_rendering.py -v`
Expected: PASS

**Step 5: Commit**

```bash
git add hr_autoresearch/reports/templates.py hr_autoresearch/reports/writer.py tests/reports/test_demo_report_rendering.py
git commit -m "feat: expand demo report rendering"
```

### Task 8: Add a documented demo runbook using HR sample data

**Files:**
- Modify: `README.md`
- Modify: `docs/user-guide.md`
- Create: `docs/demo-runbook.md`

**Step 1: Write the runbook**

Document:
- required input data assumptions
- the suggested demo goal
- CLI commands to run the demo
- expected outputs
- how to interpret primary vs secondary path results
- known limitations of the first blackbox demo

**Step 2: Verify the commands are aligned with actual CLI behavior**

Run the same commands in a demo workspace after implementation lands.

**Step 3: Commit**

```bash
git add README.md docs/user-guide.md docs/demo-runbook.md
git commit -m "docs: add hr blackbox demo runbook"
```

### Task 9: Run targeted verification and one real demo run

**Files:**
- Modify: `docs/plans/verification-notes-hr-autoresearch-cli-mvp.md`
- Create: `docs/plans/2026-03-18-hr-demo-blackbox-verification.md`

**Step 1: Run targeted tests**

Run:
```bash
pytest tests/protocols/test_validation_models.py \
       tests/orchestration/test_demo_executor.py \
       tests/orchestration/test_validator.py \
       tests/orchestration/test_runner_persistence.py \
       tests/cli/test_run_demo_flow.py \
       tests/reports/test_demo_report_rendering.py -v
```
Expected: PASS

**Step 2: Run broader suite**

Run:
```bash
pytest -v
```
Expected: PASS

**Step 3: Run one blackbox demo against HR sample data**

Run example:
```bash
data-research init --workspace ./demo-hr

data-research run \
  --workspace ./demo-hr \
  --data ./source-data \
  --goal "Analyze role-description and performance-indicator alignment, identify missing coverage, and explore skill overlap and organization-network explanations." \
  --domain hr \
  --planner-mode stub
```

Expected:
- plan file written
- experiment result files written
- validation files written
- report file written

**Step 4: Document observations**

Record:
- what worked
- where the framework still needed manual interpretation
- which path produced the strongest evidence
- which path remained exploratory

**Step 5: Commit**

```bash
git add docs/plans/verification-notes-hr-autoresearch-cli-mvp.md docs/plans/2026-03-18-hr-demo-blackbox-verification.md
git commit -m "docs: verify hr blackbox demo"
```

---

## Scope notes

- This plan aims for a credible demo MVP, not a fully autonomous research system.
- The primary path must reach a meaningful validation verdict.
- Secondary paths may end in partial result or feasibility verdicts.
- Deterministic execution is preferred over live-agent dependence for repeatability.
- Framework improvements should remain generic even when validated using HR data.
