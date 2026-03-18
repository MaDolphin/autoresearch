# Generalize Code Naming to Data Research Implementation Plan

> **For Claude:** REQUIRED SUB-SKILL: Use superpowers:executing-plans to implement this plan task-by-task.

**Goal:** Migrate the codebase from HR-specific package/CLI naming toward generic framework naming by introducing `data_research` and `data-research` while preserving compatibility with `hr_autoresearch` and `hr-research` during the transition.

**Architecture:** Use a staged compatibility migration rather than a flag-day rename. First add a new top-level `data_research` package and a new `data-research` CLI entrypoint that delegate to the current implementation. Then gradually move imports, tests, and user-facing examples to the new name while keeping the old names as legacy aliases until the tree is stable.

**Tech Stack:** Python 3.12, Typer CLI, pytest, setuptools/pyproject entry points, filesystem-backed YAML workspace state.

---

### Task 1: Add package-name transition tests

**Files:**
- Create: `tests/test_package_aliases.py`
- Modify: `pyproject.toml`

**Step 1: Write the failing test**

```python
import importlib


def test_new_package_name_imports():
    pkg = importlib.import_module("data_research")
    assert pkg is not None


def test_legacy_package_name_still_imports():
    pkg = importlib.import_module("hr_autoresearch")
    assert pkg is not None
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_package_aliases.py -v`
Expected: FAIL with `ModuleNotFoundError: No module named 'data_research'`

**Step 3: Write minimal implementation**

- Add a new top-level package directory `data_research/`
- Create `data_research/__init__.py`
- Re-export the public package version and top-level symbols from `hr_autoresearch`
- Update packaging configuration in `pyproject.toml` so the new package is installed

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_package_aliases.py -v`
Expected: PASS

**Step 5: Commit**

```bash
git add tests/test_package_aliases.py data_research/__init__.py pyproject.toml
git commit -m "feat: add generic package compatibility alias"
```

### Task 2: Add CLI-name transition tests

**Files:**
- Modify: `tests/test_import.py`
- Modify: `pyproject.toml`
- Test: `tests/test_import.py`

**Step 1: Write the failing test**

Add assertions that both entrypoints are declared:

```python
from importlib.metadata import entry_points


def test_cli_entry_points_include_new_and_legacy_names():
    console_scripts = {ep.name for ep in entry_points(group="console_scripts")}
    assert "data-research" in console_scripts
    assert "hr-research" in console_scripts
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_import.py -v`
Expected: FAIL because only `hr-research` is registered

**Step 3: Write minimal implementation**

- Add a second console script entrypoint in `pyproject.toml`
- Point both `data-research` and `hr-research` at the same Typer app object

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_import.py -v`
Expected: PASS

**Step 5: Commit**

```bash
git add pyproject.toml tests/test_import.py
git commit -m "feat: add generic cli entrypoint"
```

### Task 3: Introduce a generic CLI module alias

**Files:**
- Create: `data_research/cli/__init__.py`
- Create: `data_research/cli/main.py`
- Modify: `tests/test_import.py`
- Test: `tests/test_import.py`

**Step 1: Write the failing test**

```python
def test_generic_cli_module_imports():
    from data_research.cli.main import app
    assert app is not None
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_import.py::test_generic_cli_module_imports -v`
Expected: FAIL because `data_research.cli` does not exist

**Step 3: Write minimal implementation**

- Create `data_research/cli/main.py`
- Re-export `app` from `hr_autoresearch.cli.main`
- Keep behavior identical; do not fork CLI logic yet

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_import.py::test_generic_cli_module_imports -v`
Expected: PASS

**Step 5: Commit**

```bash
git add data_research/cli/__init__.py data_research/cli/main.py tests/test_import.py
git commit -m "feat: add generic cli module alias"
```

### Task 4: Add compatibility and deprecation messaging

**Files:**
- Modify: `hr_autoresearch/cli/main.py`
- Modify: `hr_autoresearch/cli/commands/init.py`
- Test: `tests/cli/test_init_command.py`

**Step 1: Write the failing test**

Add a targeted assertion that user-facing help text or init output identifies the framework generically and optionally notes the legacy CLI name.

```python
def test_init_output_uses_generic_framework_language(runner, tmp_path):
    result = runner.invoke(app, ["init", "--workspace", str(tmp_path / "demo")])
    assert "Data Research" in result.stdout
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/cli/test_init_command.py::test_init_output_uses_generic_framework_language -v`
Expected: FAIL because output still says `HR AutoResearch`

**Step 3: Write minimal implementation**

- Update Typer app help text to say `Data Research Framework CLI`
- Update `init` success message to use generic framework wording
- If desired, mention that `hr-research` remains a legacy compatibility command

**Step 4: Run test to verify it passes**

Run: `pytest tests/cli/test_init_command.py::test_init_output_uses_generic_framework_language -v`
Expected: PASS

**Step 5: Commit**

```bash
git add hr_autoresearch/cli/main.py hr_autoresearch/cli/commands/init.py tests/cli/test_init_command.py
git commit -m "refactor: generalize cli messaging"
```

### Task 5: Add workspace naming compatibility notes without breaking state paths

**Files:**
- Modify: `hr_autoresearch/core/paths.py`
- Modify: `docs/user-guide.md`
- Test: `tests/cli/test_init_command.py`

**Step 1: Write the failing test**

Add a test capturing the intended behavior for this phase: legacy `.hr-research/` workspace state remains unchanged for compatibility.

```python
def test_workspace_state_dir_remains_legacy_for_compatibility(tmp_path):
    from hr_autoresearch.core.paths import WorkspacePaths
    paths = WorkspacePaths.for_root(tmp_path)
    assert paths.state_dir.name == ".hr-research"
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/cli/test_init_command.py::test_workspace_state_dir_remains_legacy_for_compatibility -v`
Expected: FAIL if the behavior is undocumented or the helper is not imported in the test module

**Step 3: Write minimal implementation**

- Keep `.hr-research/` unchanged in this migration phase
- Add comments/doc notes explaining that workspace directory migration is deferred to avoid breaking existing workspaces

**Step 4: Run test to verify it passes**

Run: `pytest tests/cli/test_init_command.py::test_workspace_state_dir_remains_legacy_for_compatibility -v`
Expected: PASS

**Step 5: Commit**

```bash
git add hr_autoresearch/core/paths.py docs/user-guide.md tests/cli/test_init_command.py
git commit -m "docs: preserve legacy workspace state directory during rename"
```

### Task 6: Add import-path migration tests for core modules

**Files:**
- Create: `tests/test_generic_import_paths.py`
- Create: `data_research/protocols/__init__.py`
- Create: `data_research/orchestration/__init__.py`
- Create: `data_research/artifacts/__init__.py`
- Create: `data_research/domains/__init__.py`
- Create: `data_research/sdk/__init__.py`

**Step 1: Write the failing test**

```python
from data_research.protocols import ResearchPlan
from data_research.artifacts import ArtifactRegistry
from data_research.orchestration import create_plan
from data_research.domains import DomainRegistry
from data_research.sdk import build_sdk_options


def test_generic_import_paths_resolve_core_symbols():
    assert ResearchPlan is not None
    assert ArtifactRegistry is not None
    assert create_plan is not None
    assert DomainRegistry is not None
    assert build_sdk_options is not None
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_generic_import_paths.py -v`
Expected: FAIL because those package paths do not exist yet

**Step 3: Write minimal implementation**

- Create package-level re-export modules under `data_research/`
- Re-export stable public symbols from current `hr_autoresearch` modules
- Avoid moving implementation files yet

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_generic_import_paths.py -v`
Expected: PASS

**Step 5: Commit**

```bash
git add data_research tests/test_generic_import_paths.py
git commit -m "feat: add generic import paths for core modules"
```

### Task 7: Migrate tests to prefer generic imports where practical

**Files:**
- Modify: `tests/test_import.py`
- Modify: `tests/protocols/test_protocol_models.py`
- Modify: `tests/orchestration/test_planner.py`
- Modify: `tests/domains/test_domain_registry.py`
- Modify: additional tests that only validate framework-generic behavior

**Step 1: Write the failing test**

Convert one small test module at a time to import from `data_research` instead of `hr_autoresearch`.

Example:

```python
from data_research.protocols import ResearchPlan
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/protocols/test_protocol_models.py -v`
Expected: FAIL if any needed alias path is missing

**Step 3: Write minimal implementation**

- Fill any missing re-exports in `data_research/`
- Keep HR-domain-specific tests on `hr_autoresearch.domains.hr` until the generic layer is stable

**Step 4: Run test to verify it passes**

Run: `pytest tests/protocols/test_protocol_models.py tests/orchestration/test_planner.py tests/domains/test_domain_registry.py -v`
Expected: PASS

**Step 5: Commit**

```bash
git add tests data_research
git commit -m "test: prefer generic import paths for framework modules"
```

### Task 8: Move documentation examples to the new CLI while retaining legacy examples where useful

**Files:**
- Modify: `README.md`
- Modify: `docs/user-guide.md`
- Modify: `docs/cli-reference.md`
- Modify: `docs/README.md`

**Step 1: Write the failing test**

Add a small doc consistency test or script target if desired, for example a grep-based check in CI notes:

```bash
rg -n '^data-research ' README.md docs
```

**Step 2: Run check to verify it fails**

Run: `rg -n '^data-research ' README.md docs`
Expected: no matches or incomplete migration

**Step 3: Write minimal implementation**

- Make `data-research` the primary documented CLI
- Keep `hr-research` only in compatibility notes or HR-specific examples
- Make sure framework-level docs do not frame HR as the product

**Step 4: Run check to verify it passes**

Run: `rg -n '^data-research ' README.md docs`
Expected: primary examples now use `data-research`

**Step 5: Commit**

```bash
git add README.md docs
git commit -m "docs: make generic cli name primary"
```

### Task 9: Add legacy-package deprecation tests and warning policy

**Files:**
- Create: `tests/test_legacy_name_policy.py`
- Modify: `hr_autoresearch/__init__.py`
- Modify: `hr_autoresearch/cli/main.py`

**Step 1: Write the failing test**

```python
import warnings


def test_legacy_package_emits_deprecation_warning_once():
    with warnings.catch_warnings(record=True) as caught:
        warnings.simplefilter("always")
        __import__("hr_autoresearch")
    assert any("legacy" in str(item.message).lower() for item in caught)
```

**Step 2: Run test to verify it fails**

Run: `pytest tests/test_legacy_name_policy.py -v`
Expected: FAIL because no warning is emitted yet

**Step 3: Write minimal implementation**

- Decide whether to warn on package import, CLI help output, or both
- Prefer a low-noise policy: warn in CLI help/about path first, and only add import warnings if they do not pollute tests
- If import warnings are too noisy, update this task to assert a documented no-warning compatibility policy for Python imports

**Step 4: Run test to verify it passes**

Run: `pytest tests/test_legacy_name_policy.py -v`
Expected: PASS

**Step 5: Commit**

```bash
git add tests/test_legacy_name_policy.py hr_autoresearch/__init__.py hr_autoresearch/cli/main.py
git commit -m "refactor: define legacy naming policy"
```

### Task 10: Run full verification and document the next rename phase

**Files:**
- Modify: `docs/plans/verification-notes-hr-autoresearch-cli-mvp.md`
- Create: `docs/plans/2026-03-18-package-move-followup.md` (optional follow-up notes)

**Step 1: Run targeted verification during development**

Run:
```bash
pytest tests/test_package_aliases.py tests/test_generic_import_paths.py tests/test_import.py tests/cli/test_init_command.py -v
```
Expected: PASS

**Step 2: Run full suite**

Run:
```bash
pytest -v
```
Expected: PASS

**Step 3: Update verification notes**

Document:
- new package alias behavior
- new CLI alias behavior
- unchanged workspace directory compatibility
- legacy-name policy
- what still remains for a future true package move

**Step 4: Commit**

```bash
git add docs/plans/verification-notes-hr-autoresearch-cli-mvp.md docs/plans/2026-03-18-package-move-followup.md
git commit -m "docs: record naming migration verification"
```

---

## Scope notes

- This plan intentionally does **not** move implementation files out of `hr_autoresearch/` yet.
- This plan intentionally does **not** rename `.hr-research/` workspace state yet.
- This plan intentionally does **not** remove `hr-research` or `hr_autoresearch` yet.
- The outcome of this phase is a safe compatibility layer that makes generic naming primary for new users while preserving old paths.

## Future follow-up after this plan

1. Move internal implementation modules from `hr_autoresearch/` to `data_research/`
2. Update imports repo-wide to prefer `data_research`
3. Decide whether to migrate `.hr-research/` workspace state to a generic name with automatic upgrade logic
4. Remove legacy aliases only after at least one stable release cycle
