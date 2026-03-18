# Developer Guide

## Codebase structure

### `data_research/protocols/`
Data contracts for plans, experiments, validations, artifacts, and reports.

### `data_research/orchestration/`
Planning, planner context, runner, deterministic demo execution, validation, and synthesis logic.

### `data_research/profiling/`
Data scanning and summarization.

### `data_research/artifacts/`
Filesystem-backed artifact registry and store.

### `data_research/reports/`
Report rendering and writing.

### `data_research/sdk/`
Claude Agent SDK integration, agent factory, and planner services.

### `data_research/agents/`
Fixed agent prompt templates and dynamic specialist prompt helpers.

### `data_research/domains/`
Domain adapter layer. Domain-specific logic belongs here.

## Repository conventions

### Framework code
Framework runtime code lives under `data_research/`.

### Input data
Local user/sample data lives under `source-data/` and should remain git-ignored.

### Project workspaces
Framework-created research workspaces should live under `auto-research-project/<project-name>/`.

### Historical files
Legacy non-framework files live under `archive/legacy-autoresearch/` and are not part of the active framework runtime.

## Development rules of thumb

- Keep framework core domain-agnostic
- Put domain logic behind adapters
- Prefer protocol-driven behavior over ad hoc dictionaries
- Keep artifacts traceable and reusable
- Let reports summarize evidence, not assumptions

## Current extension points

### Planner integration
- `data_research/sdk/client.py`
- `data_research/orchestration/planner.py`
- `data_research/orchestration/planner_context.py`

### Experiment execution
- `data_research/orchestration/runner.py`
- `data_research/orchestration/spawner.py`
- future adapter-backed execution modules

### Report generation
- `data_research/orchestration/synthesizer.py`
- `data_research/reports/templates.py`
- `data_research/reports/writer.py`

### Domain behavior
- `data_research/domains/base.py`
- `data_research/domains/registry.py`
- `data_research/domains/<name>/adapter.py`
