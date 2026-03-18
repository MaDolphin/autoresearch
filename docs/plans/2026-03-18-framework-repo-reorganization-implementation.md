# Framework Repository Reorganization Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Reorganize the repository so the root contains only framework-owned structure, migrate the main package from `hr_autoresearch` to `data_research`, standardize project workspaces under `auto-research-project/<project-name>/`, and archive historical non-framework files.

**Architecture:** Treat this as a repository-boundary correction rather than a feature addition. Move framework code to a generic package path, update all imports and entrypoints, redirect documented workspace usage into `auto-research-project/`, archive legacy files, and clean root-level runtime clutter while preserving the current internal `.hr-research/` state directory for compatibility.

**Tech Stack:** Python 3.12, Typer CLI, pytest, setuptools/pyproject, Markdown docs, filesystem-backed YAML workspace state.

---

### Task 1: Add tests for the new primary package path and remove old-package dependency from tests

**Files:**
- Modify: `tests/test_import.py`
- Modify: `tests/test_package_aliases.py`
- Modify: selected tests that still import `hr_autoresearch`

**Step 1: Write the failing test**

Convert core tests to import from `data_research` instead of `hr_autoresearch`.

Example:

```python
from data_research import __version__


def test_package_imports():
    assert isinstance(__version__, str)
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_import.py tests/test_package_aliases.py -v`
Expected: FAIL because primary imports still assume `hr_autoresearch`

**Step 3: Write minimal implementation**

- Update tests so `data_research` is the primary import path
- Remove expectations that require `hr_autoresearch` to remain available

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_import.py tests/test_package_aliases.py -v`
Expected: PASS

**Step 5: Commit**

```bash
git add tests/test_import.py tests/test_package_aliases.py tests
git commit -m "test: make data_research the primary package path"
```

### Task 2: Move framework package code from `hr_autoresearch/` to `data_research/`

**Files:**
- Move: `hr_autoresearch/*` → `data_research/*`
- Remove: `hr_autoresearch/`
- Modify: `pyproject.toml`

**Step 1: Run a failing import test**

Run: `pytest tests/test_import.py -v`
Expected: FAIL until imports and packaging are fully aligned

**Step 2: Write minimal implementation**

- Move the package tree into `data_research/`
- Update package discovery in `pyproject.toml`
- Update console entrypoints to point at `data_research.cli.main:app`
- Remove `hr_autoresearch/` from active package discovery

**Step 3: Run targeted tests**

Run: `pytest tests/test_import.py tests/cli/test_init_command.py tests/cli/test_plan_command.py -v`
Expected: PASS

**Step 4: Commit**

```bash
git add data_research pyproject.toml
git rm -r hr_autoresearch
git commit -m "refactor: move framework package to data_research"
```

### Task 3: Update imports repo-wide

**Files:**
- Modify: all Python source files under `data_research/`
- Modify: all tests under `tests/`

**Step 1: Write the failing test**

Run a representative module group after package move:

```bash
pytest tests/orchestration/test_demo_executor.py tests/domains/hr/test_hr_adapter.py tests/sdk/test_planner_services.py -v
```

Expected: FAIL until imports are updated

**Step 2: Write minimal implementation**

- Replace all `hr_autoresearch.` imports with `data_research.`
- Keep import updates mechanical and behavior-preserving

**Step 3: Run targeted verification**

Run:
```bash
pytest tests/orchestration/test_demo_executor.py tests/domains/hr/test_hr_adapter.py tests/sdk/test_planner_services.py -v
```
Expected: PASS

**Step 4: Commit**

```bash
git add data_research tests
git commit -m "refactor: update imports to data_research"
```

### Task 4: Standardize project workspaces under `auto-research-project/`

**Files:**
- Modify: `data_research/core/paths.py`
- Modify: `data_research/cli/commands/init.py`
- Modify: `data_research/cli/commands/profile.py`
- Modify: `data_research/cli/commands/plan.py`
- Modify: `data_research/cli/commands/run.py`
- Create or modify: tests for workspace path expectations

**Step 1: Write the failing test**

Add a CLI test that uses a workspace under `auto-research-project/demo` and expects outputs there.

```python
def test_init_creates_workspace_under_auto_research_project(tmp_path):
    workspace = tmp_path / "auto-research-project" / "demo"
    ...
    assert (workspace / "plans").exists()
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/cli/test_init_command.py tests/cli/test_run_demo_flow.py -v`
Expected: FAIL until tests and docs are aligned with the standardized workspace convention

**Step 3: Write minimal implementation**

- Preserve explicit `--workspace` behavior
- Make docs/tests/examples use `auto-research-project/<name>` consistently
- Add helper comments or lightweight checks if needed, but avoid forcing one fixed absolute location in code

**Step 4: Run targeted tests**

Run: `pytest tests/cli/test_init_command.py tests/cli/test_run_demo_flow.py -v`
Expected: PASS

**Step 5: Commit**

```bash
git add data_research/core/paths.py data_research/cli tests/cli
git commit -m "refactor: standardize project workspace layout"
```

### Task 5: Archive historical legacy files

**Files:**
- Create: `archive/legacy-autoresearch/`
- Move: `prepare.py`
- Move: `train.py`
- Move: `program.md`
- Move: `analysis.ipynb`
- Move: `progress.png`
- Modify: `README.md`

**Step 1: Verify no active framework code depends on these files**

Run:
```bash
rg -n "prepare.py|train.py|program.md|analysis.ipynb|progress.png" README.md docs data_research tests
```
Expected: references are documentation-only or absent

**Step 2: Write minimal implementation**

- Create archive directory
- Move the legacy files into it
- Update README to clarify that this archive is historical context, not active framework runtime code

**Step 3: Verify file locations**

Run:
```bash
find archive/legacy-autoresearch -maxdepth 1 -type f | sort
```
Expected: moved files appear there

**Step 4: Commit**

```bash
git add archive/legacy-autoresearch README.md
git rm prepare.py train.py program.md analysis.ipynb progress.png
git commit -m "chore: archive legacy autoresearch files"
```

### Task 6: Clean root-level runtime clutter and ignore non-framework outputs

**Files:**
- Modify: `.gitignore`
- Remove local runtime output directories from repository root if present
- Optionally create: `auto-research-project/.gitkeep`

**Step 1: Verify current clutter**

Run:
```bash
find . -maxdepth 1 \( -name '.hr-research' -o -name 'plans' -o -name 'experiments' -o -name 'validations' -o -name 'artifacts' -o -name 'reports' \)
```

**Step 2: Write minimal implementation**

- Ensure root-level runtime outputs are ignored
- Remove local root-level runtime output directories from the working tree if they are generated artifacts
- Add `auto-research-project/.gitkeep` if needed so the directory exists in the repo

**Step 3: Verify ignore behavior**

Run:
```bash
git status --short --ignored
```
Expected: root-level runtime clutter is ignored or removed

**Step 4: Commit**

```bash
git add .gitignore auto-research-project/.gitkeep
git commit -m "chore: isolate runtime outputs from framework root"
```

### Task 7: Update docs to reflect the new framework/package structure

**Files:**
- Modify: `README.md`
- Modify: `docs/README.md`
- Modify: `docs/overview.md`
- Modify: `docs/user-guide.md`
- Modify: `docs/developer-guide.md`
- Modify: `docs/adapters.md`
- Modify: `docs/cli-reference.md`
- Modify: `docs/architecture.md`
- Modify: `docs/demo-runbook.md`
- Modify: `docs/work-summary.md`

**Step 1: Write doc consistency checks**

Run:
```bash
rg -n "hr_autoresearch|hr-research init|--workspace ./demo|prepare.py|train.py" README.md docs
```
Expected: find stale references to old package paths, old workspace examples, or root-level legacy runtime framing

**Step 2: Write minimal implementation**

- Replace code-path references with `data_research`
- Update usage examples to `auto-research-project/<project-name>`
- Clarify that `source-data/` is input data and `auto-research-project/` is workspace output root
- Note that legacy training files live under `archive/legacy-autoresearch/`

**Step 3: Re-run consistency checks**

Run:
```bash
rg -n "hr_autoresearch|prepare.py|train.py" README.md docs
```
Expected: only intentionally historical references remain

**Step 4: Commit**

```bash
git add README.md docs
git commit -m "docs: align repository docs with framework structure"
```

### Task 8: Update verification docs and add a repository layout summary

**Files:**
- Modify: `docs/plans/verification-notes-hr-autoresearch-cli-mvp.md`
- Modify: `docs/plans/2026-03-18-hr-demo-blackbox-verification.md`
- Optionally create: `docs/repository-layout.md`

**Step 1: Write minimal implementation**

Document:
- new package path
- project workspace root convention
- archive location for historical files
- sensitive-data handling under `source-data/`

**Step 2: Verify references**

Run:
```bash
rg -n "hr_autoresearch|archive/legacy-autoresearch|auto-research-project|source-data/" docs/plans docs
```
Expected: docs reflect the new structure accurately

**Step 3: Commit**

```bash
git add docs/plans docs/repository-layout.md
 git commit -m "docs: record repository reorganization"
```

### Task 9: Run full verification after reorganization

**Files:**
- No new product files required beyond prior tasks

**Step 1: Run the full suite**

Run:
```bash
pytest -v
```
Expected: PASS

**Step 2: Run one smoke demo using standardized workspace layout**

Run example:
```bash
python -m data_research.cli.main init --workspace auto-research-project/demo-hr
python -m data_research.cli.main run --workspace auto-research-project/demo-hr --data ./source-data --goal "Analyze role-description and performance-indicator alignment, identify missing coverage, and explore skill overlap and organization-network explanations." --domain hr
```
Expected:
- outputs written under `auto-research-project/demo-hr/`
- no root-level runtime clutter created

**Step 3: Commit verification docs if updated**

```bash
git add docs
 git commit -m "docs: verify repository reorganization"
```

---

## Scope notes

- This plan intentionally removes `hr_autoresearch/` as the primary package path.
- This plan intentionally keeps `.hr-research/` as the internal workspace state directory for now.
- This plan standardizes where projects live without requiring a separate service or platform layer.
- This plan treats `source-data/` as local/sensitive input data that must remain ignored by git.
