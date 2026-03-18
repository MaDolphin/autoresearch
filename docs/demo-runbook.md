# HR Blackbox Demo Runbook

This runbook describes how to use the HR sample data as the first blackbox demo corpus for the Data Research Framework.

## Commands

### 1. Initialize a workspace

```bash
data-research init --workspace auto-research-project/demo-hr
```

### 2. Optionally inspect the profile first

```bash
data-research profile --workspace auto-research-project/demo-hr --data source-data
```

### 3. Generate a plan

```bash
data-research plan \
  --workspace auto-research-project/demo-hr \
  --data source-data \
  --goal "Analyze role-description and performance-indicator alignment, identify missing coverage, and explore skill overlap and organization-network explanations." \
  --domain hr \
  --planner-mode stub
```

### 4. Run the blackbox demo

```bash
data-research run \
  --workspace auto-research-project/demo-hr \
  --data source-data \
  --goal "Analyze role-description and performance-indicator alignment, identify missing coverage, and explore skill overlap and organization-network explanations." \
  --domain hr
```

## Expected outputs

After a successful run, the workspace should contain:

- `auto-research-project/demo-hr/plans/*.yaml`
- `auto-research-project/demo-hr/experiments/*.yaml`
- `auto-research-project/demo-hr/validations/*.yaml`
- `auto-research-project/demo-hr/reports/*.md`
- `auto-research-project/demo-hr/.hr-research/profile.yaml`
- `auto-research-project/demo-hr/.hr-research/artifacts.yaml`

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
