# HR Blackbox Demo Verification

**Date:** 2026-03-18
**Workspace:** `demo-hr-real`
**Data source:** `/Users/hhk/Github/autoresearch/source-data`
**Mode:** stub planner + deterministic demo execution
**Domain adapter:** `hr`

## Goal used

> Analyze role-description and performance-indicator alignment, identify missing coverage, and explore skill overlap and organization-network explanations.

## Commands executed

```bash
python -m hr_autoresearch.cli.main init --workspace demo-hr-real

python -m hr_autoresearch.cli.main run \
  --workspace demo-hr-real \
  --data /Users/hhk/Github/autoresearch/source-data \
  --goal "Analyze role-description and performance-indicator alignment, identify missing coverage, and explore skill overlap and organization-network explanations." \
  --domain hr
```

## Outputs produced

### Plan
- `demo-hr-real/plans/plan_20260318091508889802.yaml`

### Experiments
- `demo-hr-real/experiments/exp_20260318091508890856.yaml`
- `demo-hr-real/experiments/exp_20260318091508890892.yaml`

### Validations
- `demo-hr-real/validations/exp_20260318091508890856.yaml`
- `demo-hr-real/validations/exp_20260318091508890892.yaml`

### Report
- `demo-hr-real/reports/report_20260318091508917021.md`

## What was validated

### Workflow validation
The framework completed:
- goal intake
- plan generation
- multi-path experiment execution
- validation generation
- report synthesis
- workspace persistence

### Proposal validation
The generated plan included two candidate paths derived from the HR adapter and available source signals:
- `jd_pbc_alignment`
- `skill_overlap`

`org_network` was not proposed in this run because the sample corpus did not expose meeting/email-like source signals through the current detector.

### Execution validation
Two experiment manifests were written and persisted separately. This confirmed that the previous ID-collision issue was fixed.

### Validation validation
Two validation reports were written separately and aligned with the two experiment manifests.

### Report validation
The report correctly summarized:
- plan metadata
- two executed experiments
- two validation verdicts
- current open questions

## Key findings from this demo run

- The HR sample corpus produced a strong primary-path signal for `jd_pbc_alignment`.
- The deterministic execution layer reported:
  - `321` JD sources
  - `1` PBC source
  - `1` comparable alignment pair at the current source-family granularity
- The secondary path `skill_overlap` also executed and produced a coarse source-level overlap summary.

## Current limitations observed

- The primary-path result is still based on source-family counts, not deep field extraction.
- `skill_overlap` remains a shallow MVP summary rather than normalized skill analysis.
- `org_network` was not exercised because the current corpus did not expose the expected relationship-signal file patterns.
- The planner and execution layers are now better aligned, but execution is still deterministic MVP logic rather than specialist-agent execution.

## Outcome

This verification run supports the claim that the Data Research Framework now has a working blackbox demo MVP for:

- goal
- proposal
- experiment
- validation
- report

using the HR adapter as the first sample domain.
