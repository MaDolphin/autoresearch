# User Guide

## What a user does with this framework

A user does not need to design the internal architecture. The user provides:

- a workspace
- a source-data directory
- a research goal
- optionally a domain and planner mode

The framework then profiles the data, plans research paths, and writes outputs to the workspace.

## Basic workflow

### 1. Initialize a workspace

```bash
hr-research init --workspace ./demo
```

This creates:

- `.hr-research/`
- `plans/`
- `experiments/`
- `artifacts/`
- `reports/`
- `research.yaml`

### 2. Profile the input data

```bash
hr-research profile --workspace ./demo --data ./data
```

This writes profile outputs describing supported files and what the framework can see.

### 3. Generate a research plan

```bash
hr-research plan --workspace ./demo --data ./data --goal "Analyze alignment"
```

Optional:

```bash
hr-research plan --workspace ./demo --data ./data --goal "Analyze alignment" --domain hr --planner-mode stub
```

### 4. Run the framework

```bash
hr-research run --workspace ./demo --data ./data --goal "Analyze alignment"
```

This currently produces a report skeleton and preserves workspace outputs.

### 5. Inspect artifacts

```bash
hr-research artifacts list --workspace ./demo
hr-research artifacts show <artifact-id> --workspace ./demo
```

## Planner modes

### `stub`
Use this when you want deterministic local behavior or do not have a live Claude setup.

### `live`
Use this when you have working Claude Agent SDK credentials and want the `research-planner` agent to generate plans.

## Domain selection

Use `--domain` when you want the framework to use a specific adapter.

Example:

```bash
hr-research plan --workspace ./demo --data ./data --goal "Analyze role alignment" --domain hr --planner-mode stub
```

## Using the framework on projects beyond the HR example

To use this framework on another project:

1. Prepare a new source-data directory
2. Add or select the right domain adapter
3. Run the same CLI flow
4. Review plans, artifacts, and reports

The CLI is designed so the workflow remains stable even when the domain changes.

## What is real vs placeholder today

### Real today
- workspace creation
- profiling
- adapter-aware planning context
- artifact and report persistence
- CLI flow

### Placeholder / partial today
- fully real specialist execution in `run`
- deep extraction from Excel/Word/email/meeting data
- full report synthesis from executed experiments

## Troubleshooting

### Live planner fails
Use `--planner-mode stub` or configure fallback behavior in `research.yaml`.

### No artifacts listed
That is expected in the current MVP if no real specialist experiment has registered outputs yet.

### Source-data coverage is incomplete
That is normal. The framework should report incomplete coverage rather than assuming all sources align perfectly.
