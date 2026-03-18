# Framework Repository Reorganization Design

**Date:** 2026-03-18
**Status:** Approved for planning

## Goal

Reorganize the repository so that the repository root clearly represents the framework itself, not an HR-specific product or a mix of framework and historical experiment files.

The reorganization should establish these boundaries:

- `data_research/` is the framework package
- `data_research/domains/hr/` is the HR adapter
- `source-data/` is the local input-data directory for user-provided or sample data
- `auto-research-project/<project-name>/` is where framework-created workspaces live
- `archive/legacy-autoresearch/` is where historical non-framework experiment files live

## Problem statement

The repository currently mixes several concerns:

1. framework source code
2. HR-specific historical naming in the main package path
3. runtime output directories appearing at the repository root
4. legacy autoresearch experiment files unrelated to the current framework runtime

This makes the project boundary confusing. The repository root should describe the framework, while the HR domain should appear only as a domain adapter and demo corpus.

## Design principles

### 1. Repository root should represent the framework
The root should contain framework code, docs, tests, configuration, and intentionally retained input directories such as `source-data/`.

### 2. HR is only a domain adapter
HR-specific code should live under the generic framework package boundary:
- `data_research/domains/hr/`

### 3. Runtime projects should not pollute repository root
Workspace outputs such as plans, experiments, validations, artifacts, and reports should be created inside:
- `auto-research-project/<project-name>/`

### 4. Historical experiment files should be archived, not left in the main path
Legacy files from the original autoresearch experiment should be preserved for reference, but removed from the root path and placed into:
- `archive/legacy-autoresearch/`

### 5. Sensitive input data stays local and ignored
`source-data/` should remain ignored by git because it contains private or sensitive local data.

## Target structure

```text
autoresearch/
├── README.md
├── pyproject.toml
├── data_research/
│   ├── agents/
│   ├── artifacts/
│   ├── cli/
│   ├── core/
│   ├── domains/
│   │   └── hr/
│   ├── orchestration/
│   ├── profiling/
│   ├── protocols/
│   ├── reports/
│   ├── representations/
│   ├── sdk/
│   └── utils/
├── docs/
├── tests/
├── source-data/
├── auto-research-project/
│   └── <project-name>/
│       ├── .hr-research/
│       ├── plans/
│       ├── experiments/
│       ├── validations/
│       ├── artifacts/
│       └── reports/
└── archive/
    └── legacy-autoresearch/
        ├── prepare.py
        ├── train.py
        ├── program.md
        ├── analysis.ipynb
        └── progress.png
```

## Naming decisions

### Framework package
The primary framework package should now be:
- `data_research`

The old `hr_autoresearch` package should be removed rather than kept as a compatibility layer in this reorganization phase.

### Workspace location
User-created or framework-created research workspaces should be placed under:
- `auto-research-project/<project-name>/`

### Internal state directory
The workspace state directory may remain as:
- `.hr-research/`

for this phase only, to avoid coupling repository/package migration with workspace-state migration.

## Repository cleanup scope

### Move to archive
- `prepare.py`
- `train.py`
- `program.md`
- `analysis.ipynb`
- `progress.png`

### Remove from root runtime clutter
Repository-root runtime directories should not be part of the long-term structure:
- `.hr-research/`
- `plans/`
- `experiments/`
- `validations/`
- `artifacts/`
- `reports/`

### Keep at root
- `source-data/`
- framework code
- docs
- tests
- packaging/config files

## Documentation implications

The docs should be updated so that:
- code references point to `data_research/...`
- examples use `auto-research-project/<project-name>`
- `source-data/` is documented as input data
- the archive folder is documented as historical context, not active runtime code

## Expected outcome

After this reorganization:
- the repository root cleanly represents the framework
- the codebase no longer presents HR as the main package identity
- workspace outputs have a dedicated project container
- legacy experiment files are preserved without cluttering active framework paths
- framework usage becomes easier to explain to users and contributors
