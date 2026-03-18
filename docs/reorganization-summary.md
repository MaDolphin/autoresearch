# Repository Reorganization Summary

## Purpose

This reorganization corrected the repository boundary so that the repository root now represents the **Data Research Framework** itself, instead of a mix of framework code, HR-shaped package naming, runtime outputs, and legacy experiment files.

## What changed

### 1. Framework package naming
The active framework package is now:
- `data_research/`

The old top-level `hr_autoresearch/` package was removed from active runtime structure.

### 2. HR is now only a domain adapter
HR-specific code now lives under:
- `data_research/domains/hr/`

This reflects the intended architecture: the framework is domain-agnostic, and HR is the first adapter/demo domain.

### 3. Project workspace layout was standardized
Framework-created workspaces are now expected under:
- `auto-research-project/<project-name>/`

A project workspace contains runtime outputs such as:
- `.hr-research/`
- `plans/`
- `experiments/`
- `validations/`
- `artifacts/`
- `reports/`

### 4. Input data boundary was clarified
Input data remains under:
- `source-data/`

This directory is local/sensitive input data and remains ignored by git.

### 5. Historical files were archived
Legacy files from the original autoresearch training experiment were moved to:
- `archive/legacy-autoresearch/`

Archived files include:
- `prepare.py`
- `train.py`
- `program.md`
- `analysis.ipynb`
- `progress.png`

### 6. Root-level runtime clutter was removed
Repository-root runtime output directories were cleaned up so they no longer pollute the framework root.

## Documentation updates

The active documentation was updated to reflect the new structure:
- `README.md`
- `docs/README.md`
- `docs/overview.md`
- `docs/user-guide.md`
- `docs/developer-guide.md`
- `docs/adapters.md`
- `docs/cli-reference.md`
- `docs/architecture.md`
- `docs/demo-runbook.md`
- `docs/work-summary.md`
- `docs/repository-layout.md`

## Verification

The reorganization was verified with:

```bash
pytest -v
```

Result:
- `40 passed in 0.38s`

A smoke demo run was also executed successfully using:

```bash
python -m data_research.cli.main init --workspace auto-research-project/demo-hr
python -m data_research.cli.main run --workspace auto-research-project/demo-hr --data source-data --goal "Analyze role-description and performance-indicator alignment, identify missing coverage, and explore skill overlap and organization-network explanations." --domain hr
```

## Resulting repository model

The repository is now organized around four clear concerns:

1. **Framework code** — `data_research/`
2. **Input data** — `source-data/`
3. **Runtime project workspaces** — `auto-research-project/`
4. **Historical archive** — `archive/legacy-autoresearch/`

## Current limitation intentionally kept

The internal workspace state directory remains:
- `.hr-research/`

This was left unchanged during the reorganization to avoid coupling package/repository restructuring with workspace-state migration.
