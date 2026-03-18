# HR Demo Blackbox Design

**Date:** 2026-03-18
**Status:** Approved for planning

## Goal

Use the HR sample data as the first blackbox demo corpus for the Data Research Framework and validate whether the framework can support an end-to-end loop of:

1. user goal input
2. proposal / planning
3. multi-direction experiments
4. validation
5. final report

The demo should prove framework flow integrity while also producing at least one credible, evidence-backed primary result.

## Scope

This is a framework demo, not an HR product. HR is used here as:

- the first adapter
- the first realistic sample corpus
- the first validation case for multi-source research behavior

The framework itself remains domain-agnostic.

## Success criteria

### Required
- A user can provide one natural-language research goal
- The system generates a structured proposal / plan
- The plan includes multiple candidate directions
- At least one primary direction executes to a validation step with traceable evidence
- The system produces a final report summarizing findings, limits, and next steps

### Desired
- Secondary directions also produce partial results or feasibility verdicts
- Validation distinguishes strong vs weak conclusions
- Outputs are deterministic enough to rerun during framework development

### Not required for this demo phase
- Fully autonomous live-agent-only execution
- Rich extraction for every file type
- Perfect business-grade HR conclusions
- Parallel execution or durable multi-session orchestration

## Demo strategy

Use a mixed execution strategy.

### Planning
- Allow `stub` and `live` planner modes
- Keep `stub` as the default for reproducibility
- Let the planner propose multiple candidate paths

### Experiment execution
- Use deterministic framework code for the first demo execution layer
- Avoid making the demo depend entirely on live agent behavior
- Record each path as a structured experiment result with evidence and limitations

### Validation
- Add explicit validation outputs rather than treating validation as implicit report text
- Use deterministic checks first:
  - structural completion checks
  - evidence consistency checks
  - data-backed summary checks

### Reporting
- Produce one unified report that combines:
  - planning summary
  - experiment results
  - validation verdicts
  - recommendations and next steps

## Research directions for the demo

### Primary path: `jd_pbc_alignment`
This is the main line that should reach the strongest conclusion.

Expected output:
- comparable entities or code buckets from JD and PBC sources
- overlap / missing / partial categories
- quantitative summary
- sample evidence cases
- validation verdict

### Secondary path: `skill_overlap`
This path should provide supplemental explanatory value.

Expected output:
- skill or keyword overlap observations
- cluster-like or grouping observations if feasible
- evidence summary
- confidence and limitations

### Secondary path: `org_network`
This path may remain exploratory in the first demo.

Expected output:
- feasibility verdict
- available relationship signals
- missing data constraints
- recommendation on whether to continue this path

## Validation model

Validation should be treated as a first-class part of the loop.

### Level 1: framework validation
Checks whether the workflow actually completed:
- plan produced
- experiments recorded
- evidence captured
- report written

### Level 2: result validation
Checks whether outputs are supported by available data:
- counts are self-consistent
- result categories map back to sources
- evidence examples are traceable

### Level 3: research validation
Checks whether each path was worthwhile:
- did the primary path answer the core user goal?
- did secondary paths add explanatory value?
- which paths should be continued, revised, or dropped?

## Anticipated framework gaps exposed by this demo

The current framework already supports planning, profiling, adapters, artifact storage, and report writing, but this demo is expected to expose missing execution-layer capabilities.

### Gap 1: path execution
`run` currently does not perform real multi-path experiments. The demo needs an execution layer that turns candidate paths into structured experiment outputs.

### Gap 2: validation objects
The framework needs an explicit way to store validation results instead of burying them in freeform report prose.

### Gap 3: synthesis across multiple paths
The report synthesizer needs to combine primary and secondary path outcomes into one coherent report.

### Gap 4: deterministic demo mode
The framework needs a stable, rerunnable demo path that does not depend on live model availability.

## Design recommendation

Build the demo as a framework-first blackbox workflow with:

- one user goal
- one primary path
- two secondary paths
- deterministic execution and validation for the first pass
- report output that clearly separates evidence, confidence, and limitations

This keeps the demo honest, repeatable, and useful for improving the framework.

## Recommended next step

Write an implementation plan that adds the minimum framework capabilities needed to support:

- multi-path experiment execution
- validation records
- multi-path report synthesis
- one repeatable HR-backed blackbox demo run
