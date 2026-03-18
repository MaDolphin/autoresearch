# HR Blackbox Demo Runbook

This runbook describes how to use the HR sample data as the first blackbox demo corpus for the Data Research Framework.

## Purpose

This demo validates whether the framework can complete an end-to-end loop:

1. user goal
2. proposal / planning
3. multi-path experiments
4. validation
5. final report

The demo is framework-oriented. HR is the first adapter and sample corpus, not the framework boundary.

## Recommended demo goal

Use a goal like this:

> Analyze role-description and performance-indicator alignment, identify missing coverage, and explore skill overlap and organization-network explanations.

This encourages the planner and adapter to consider:

- `jd_pbc_alignment`
- `skill_overlap`
- `org_network`

## Input assumptions

The demo works best when the input data contains at least:

- one JD-like source
- one PBC/performance-indicator-like source
- optionally one meeting or email-like source for exploratory network analysis

The current demo executor is deterministic and source-family driven. It does not yet do deep semantic extraction from every file type.

## Commands

### 1. Initialize a workspace

```bash
data-research init --workspace ./demo-hr
```

### 2. Optionally inspect the profile first

```bash
data-research profile --workspace ./demo-hr --data ./source-data
```

### 3. Generate a plan

```bash
data-research plan \
  --workspace ./demo-hr \
  --data ./source-data \
  --goal "Analyze role-description and performance-indicator alignment, identify missing coverage, and explore skill overlap and organization-network explanations." \
  --domain hr \
  --planner-mode stub
```

### 4. Run the blackbox demo

```bash
data-research run \
  --workspace ./demo-hr \
  --data ./source-data \
  --goal "Analyze role-description and performance-indicator alignment, identify missing coverage, and explore skill overlap and organization-network explanations." \
  --domain hr
```

## Expected outputs

After a successful run, the workspace should contain:

- `plans/*.yaml`
- `experiments/*.yaml`
- `validations/*.yaml`
- `reports/*.md`
- `.hr-research/profile.yaml`
- `.hr-research/artifacts.yaml`

## Verified sample outcome

A verified real run against the current HR sample corpus produced:

- one plan
- two experiment manifests
- two validation reports
- one synthesized report

Observed candidate paths in that verified run:

- `jd_pbc_alignment`
- `skill_overlap`

`org_network` was not proposed in that run because the current sample corpus did not expose meeting/email-like source signals through the present detector.

## How to read the results

### Primary path
`jd_pbc_alignment`

This should be the strongest path in the first demo. Look for:

- detected JD/PBC source buckets
- comparable-source counts
- core alignment findings
- validation verdict

### Secondary path
`skill_overlap`

This is a support path. Look for:

- coarse overlap observations
- evidence tied to available JD/PBC-like sources
- clear limitations about shallow extraction

### Exploratory path
`org_network`

This may remain feasibility-oriented. Look for:

- whether relationship-signal sources were found
- whether the report marks this path as exploratory or partial

## What this demo proves today

The current demo proves that the framework can:

- accept a user goal
- generate a plan
- execute multiple deterministic path experiments
- validate results explicitly
- synthesize a report
- preserve outputs in a repeatable workspace structure

## What this demo does not prove yet

The current demo does not yet prove:

- fully autonomous specialist-agent execution
- deep semantic extraction from DOCX/XLSX/email sources
- production-grade HR conclusions
- rich graph/network reconstruction

## Troubleshooting

### No `org_network` result
That is expected if the input set does not contain meeting/email-like source signals.

### Weak `skill_overlap` findings
That is expected in the current MVP because overlap is still derived from coarse source-level heuristics.

### Planner output looks generic
Use `--domain hr` and inspect the plan context. The stub planner now includes adapter-derived candidate paths, but execution remains deterministic MVP logic.

## Suggested next checks after the demo

- Inspect the report markdown for primary vs secondary path treatment
- Open the experiment YAML files and compare them to the validation YAML files
- Check whether reported source examples are traceable to the input corpus
- Note any path that should be promoted, revised, or dropped in the next framework iteration
