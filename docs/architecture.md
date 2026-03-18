# Architecture Reference

> Note: current code paths still use the historical `hr_autoresearch` package name, but the architecture described here is framework-generic.

## Runtime layers

### CLI layer
Commands in `hr_autoresearch/cli/commands/` accept user intent and workspace paths.

### Orchestration layer
Planning, context building, experiment execution, fallback handling, and synthesis.

### Protocol layer
Pydantic models describing plans, experiments, artifacts, and reports.

### SDK integration layer
Planner services, SDK options, and agent factory code.

### Domain adapter layer
Thin domain-specific translation from raw source-data patterns to generic research paths and specialist specs.

### Artifact and report layer
Filesystem-backed storage for artifacts and markdown reports.

## `plan` sequence

1. Load workspace config
2. Scan source-data into `ProfileSummary`
3. Resolve planner mode
4. Resolve domain adapter if requested
5. Build adapter-aware planner context
6. Call stub or live planner service
7. Parse summary + YAML plan
8. Save plan to `plans/`

## `run` sequence

1. Scan source-data
2. Save profile output
3. Create plan
4. Save plan
5. Build report from current placeholder execution path
6. Save report

## Planner fallback sequence

1. Try live planner if requested
2. If live planner fails, inspect fallback policy
3. If policy is `ask`, prompt the user
4. If approved, fall back to stub planner
5. Parse and save the resulting plan

## Adapter-aware planning

The planner itself remains generic. Adapters enrich the planning context with:

- domain name
- source buckets
- candidate domain-specific research paths

This prevents the planner core from becoming domain-specific.

## Near-term future architecture

Expected next steps include:

- adapter-backed real specialist execution
- richer extraction pipelines
- broader model/runtime backends
- deeper report synthesis from actual experiment evidence
