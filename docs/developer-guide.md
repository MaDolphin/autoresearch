# Developer Guide

## Codebase structure

### `hr_autoresearch/protocols/`
Data contracts for plans, experiments, artifacts, and reports.

### `hr_autoresearch/orchestration/`
Planning, planner context, runner, spawner, and synthesis logic.

### `hr_autoresearch/profiling/`
Data scanning and summarization.

### `hr_autoresearch/artifacts/`
Filesystem-backed artifact registry and store.

### `hr_autoresearch/reports/`
Report rendering and writing.

### `hr_autoresearch/sdk/`
Claude Agent SDK integration, agent factory, and planner services.

### `hr_autoresearch/agents/`
Fixed agent prompt templates and dynamic specialist prompt helpers.

### `hr_autoresearch/domains/`
Domain adapter layer. This is where domain-specific logic belongs.

## Development rules of thumb

- Keep framework core domain-agnostic
- Put domain logic behind adapters
- Prefer protocol-driven behavior over ad hoc dictionaries
- Keep artifacts traceable and reusable
- Let reports summarize evidence, not assumptions

## Current extension points

### Planner integration
- `sdk/client.py`
- `orchestration/planner.py`
- `orchestration/planner_context.py`

### Experiment execution
- `orchestration/runner.py`
- `orchestration/spawner.py`
- future adapter-backed execution modules

### Report generation
- `orchestration/synthesizer.py`
- `reports/templates.py`
- `reports/writer.py`

### Domain behavior
- `domains/base.py`
- `domains/registry.py`
- `domains/<name>/adapter.py`

## Current MVP gaps

- `run` does not yet execute real specialist experiments end-to-end
- planner output still uses a generic stub body in stub mode
- extraction remains shallow for many file types
- adapter-backed execution has not yet been completed

## Recommended way to extend

1. Identify whether the change belongs in framework core or a domain adapter
2. Add or update tests first
3. Keep documentation aligned with actual behavior
4. Preserve the research / experiment / report loop as the main product concept
