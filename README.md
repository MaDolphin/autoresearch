# Data Research Framework

CLI-first framework for goal-driven data research, validated first with an HR adapter and sample data.

## Repository structure

This repository is organized around four top-level concerns:

- `data_research/` — the framework package
- `source-data/` — local input data used for validation or user-driven research runs
- `auto-research-project/` — framework-created research workspaces
- `archive/legacy-autoresearch/` — historical files from the original autoresearch experiment, kept for reference only

## What it does

This project turns heterogeneous source material into a reusable research workflow:

- profile raw files such as Excel, Word, Markdown, and text exports
- generate a research plan from a user goal
- route domain-specific logic through thin adapters instead of hardcoding it into framework core
- run structured experiments over candidate directions
- validate findings explicitly
- save artifacts, manifests, validations, and synthesized reports

## Core loop

The framework is organized around three concepts:

1. **Research** — propose what to investigate
2. **Experiment** — test a candidate path with structured outputs
3. **Report** — summarize evidence, limits, validation, and next steps

## Documentation

- [docs/README.md](docs/README.md) — documentation index
- [docs/overview.md](docs/overview.md) — framework overview
- [docs/user-guide.md](docs/user-guide.md) — how to use the framework
- [docs/demo-runbook.md](docs/demo-runbook.md) — blackbox demo walkthrough using the HR sample adapter
- [docs/developer-guide.md](docs/developer-guide.md) — how to extend the codebase
- [docs/adapters.md](docs/adapters.md) — how to write domain adapters
- [docs/models-and-agents.md](docs/models-and-agents.md) — how to connect different agents, CLIs, and model backends
- [docs/cli-reference.md](docs/cli-reference.md) — command reference
- [docs/architecture.md](docs/architecture.md) — architecture reference
- [docs/work-summary.md](docs/work-summary.md) — milestone summary

## Primary CLI commands

- `data-research init`
- `data-research profile`
- `data-research plan`
- `data-research run`
- `data-research artifacts list`
- `data-research artifacts show`

## Quickstart

```bash
data-research init --workspace auto-research-project/demo
data-research profile --workspace auto-research-project/demo --data source-data
data-research plan --workspace auto-research-project/demo --data source-data --goal "Analyze alignment" --planner-mode stub
data-research run --workspace auto-research-project/demo --data source-data --goal "Analyze alignment"
data-research artifacts list --workspace auto-research-project/demo
```

## Project workspace convention

Framework-created or framework-managed research workspaces should live under:

- `auto-research-project/<project-name>/`

A project workspace currently contains:

- `.hr-research/`
- `plans/`
- `experiments/`
- `validations/`
- `artifacts/`
- `reports/`

## Input data convention

Local input data is expected under:

- `source-data/`

This directory is treated as sensitive/local input data and is ignored by git.

## Blackbox demo status

The framework supports a repeatable blackbox demo loop with:

- plan generation
- deterministic multi-path demo execution
- explicit validation outputs
- synthesized report generation

The first sample demo uses the HR adapter with these paths:

- `jd_pbc_alignment`
- `skill_overlap`
- `org_network`

See [docs/demo-runbook.md](docs/demo-runbook.md) for the recommended demo flow.

## Historical archive

Historical files from the original autoresearch training experiment are preserved under `archive/legacy-autoresearch/`. They are retained for reference only and are not part of the active framework runtime.

## Known limitations

- Live planner currently performs a single planning turn only.
- Demo experiment execution is deterministic MVP logic, not yet full specialist-agent execution.
- Rich extraction from Excel, Word, email, and meeting records is not implemented yet.
- Artifact storage is filesystem-backed and intentionally lightweight for the MVP.
- The internal workspace state directory still uses `.hr-research/` during the current transition phase.
