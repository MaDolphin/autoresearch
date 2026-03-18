# User Guide

## What a user does with this framework

A user provides:

- a project workspace
- an input-data directory
- a research goal
- optionally a domain and planner mode

The framework then profiles the data, plans research paths, runs the available execution flow, and writes outputs to the project workspace.

## Directory conventions

### Input data
Put local input data under `source-data/` unless you have another local directory you want to use.

### Project workspaces
Create or use project workspaces under:

- `auto-research-project/<project-name>/`

## Basic workflow

### 1. Initialize a workspace

```bash
data-research init --workspace auto-research-project/demo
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
data-research profile --workspace auto-research-project/demo --data source-data
```

### 3. Generate a research plan

```bash
data-research plan --workspace auto-research-project/demo --data source-data --goal "Analyze alignment"
```

Optional:

```bash
data-research plan --workspace auto-research-project/demo --data source-data --goal "Analyze alignment" --domain hr --planner-mode stub
```

### 4. Run the framework

```bash
data-research run --workspace auto-research-project/demo --data source-data --goal "Analyze alignment"
```

With a domain adapter like `hr`, the current MVP can:
- create a plan
- execute deterministic demo experiments
- write experiment manifests
- write validation reports
- write a synthesized markdown report

### 5. Inspect artifacts

```bash
data-research artifacts list --workspace auto-research-project/demo
data-research artifacts show <artifact-id> --workspace auto-research-project/demo
```

## First blackbox demo

The first blackbox demo uses the HR adapter as a sample domain and can execute three directions:

- `jd_pbc_alignment`
- `skill_overlap`
- `org_network`

See [demo-runbook.md](demo-runbook.md) for the full workflow and interpretation guide.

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

### Source-data coverage is incomplete
That is normal. The framework should report incomplete coverage rather than assuming all sources align perfectly.

### Why is the state directory still `.hr-research/`?
That is a temporary compatibility choice inside the workspace. The repository structure and package naming are already framework-generic.
