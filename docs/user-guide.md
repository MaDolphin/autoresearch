# User Guide

## What a user does with this framework

A user does not need to design the internal architecture. The user provides:

- a workspace
- a source-data directory
- a research goal
- optionally a domain and planner mode

The framework then profiles the data, plans research paths, runs the available execution flow, and writes outputs to the workspace.

## Basic workflow

### 1. Initialize a workspace

```bash
data-research init --workspace ./demo
```

This creates:

- `.hr-research/`
- `plans/`
- `experiments/`
- `validations/`
- `artifacts/`
- `reports/`
- `research.yaml`

### 2. Profile the input data

```bash
data-research profile --workspace ./demo --data ./data
```

This writes profile outputs describing supported files and what the framework can see.

### 3. Generate a research plan

```bash
data-research plan --workspace ./demo --data ./data --goal "Analyze alignment"
```

Optional:

```bash
data-research plan --workspace ./demo --data ./data --goal "Analyze alignment" --domain hr --planner-mode stub
```

### 4. Run the framework

```bash
data-research run --workspace ./demo --data ./data --goal "Analyze alignment"
```

With a domain adapter like `hr`, the current MVP can now:

- create a plan
- execute deterministic demo experiments
- write experiment manifests
- write validation reports
- write a synthesized markdown report

### 5. Inspect artifacts

```bash
data-research artifacts list --workspace ./demo
data-research artifacts show <artifact-id> --workspace ./demo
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
data-research plan --workspace ./demo --data ./data --goal "Analyze role alignment" --domain hr --planner-mode stub
```

## First blackbox demo

The first blackbox demo uses the HR adapter as a sample domain and can execute three directions:

- `jd_pbc_alignment`
- `skill_overlap`
- `org_network`

See [demo-runbook.md](demo-runbook.md) for the full workflow and interpretation guide.

## Using the framework on projects beyond the HR example

To use this framework on another project:

1. Prepare a new source-data directory
2. Add or select the right domain adapter
3. Run the same CLI flow
4. Review plans, experiments, validations, artifacts, and reports

The CLI is designed so the workflow remains stable even when the domain changes.

## What is real vs placeholder today

### Real today
- workspace creation
- profiling
- adapter-aware planning context
- deterministic multi-path demo execution through `run`
- validation persistence
- artifact and report persistence
- CLI flow

### Placeholder / partial today
- fully real specialist-agent execution in `run`
- deep extraction from Excel/Word/email/meeting data
- rich semantic validation beyond deterministic checks

## Troubleshooting

### Live planner fails
Use `--planner-mode stub` or configure fallback behavior in `research.yaml`.

### No artifacts listed
That can still happen in the MVP if a path produces findings or validations without creating keep-worthy artifacts.

### Source-data coverage is incomplete
That is normal. The framework should report incomplete coverage rather than assuming all sources align perfectly.

### Why is the state directory still `.hr-research/`?
That is a temporary compatibility choice during the naming transition. The framework naming is generic even though some internal path names remain legacy.
