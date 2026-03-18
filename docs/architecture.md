# Architecture Reference

## Runtime layers

### CLI layer
Commands in `data_research/cli/commands/` accept user intent and workspace paths.

### Orchestration layer
Planning, context building, experiment execution, fallback handling, validation, and synthesis.

### Protocol layer
Pydantic models describing plans, experiments, validations, artifacts, and reports.

### SDK integration layer
Planner services, SDK options, and agent factory code.

### Domain adapter layer
Thin domain-specific translation from raw input-data patterns to generic research paths and specialist specs.

### Artifact and report layer
Filesystem-backed storage for artifacts and markdown reports.

## Repository boundary

- `data_research/` contains the framework itself
- `source-data/` contains local input data
- `auto-research-project/<project-name>/` contains runtime workspaces and outputs
- `archive/legacy-autoresearch/` contains historical legacy files

## `plan` sequence

1. Load workspace config
2. Scan `source-data/` or another provided input directory into `ProfileSummary`
3. Resolve planner mode
4. Resolve domain adapter if requested
5. Build adapter-aware planner context
6. Call stub or live planner service
7. Parse summary + YAML plan
8. Save plan to the selected project workspace

## `run` sequence

1. Scan the provided input-data directory
2. Save profile output
3. Create plan
4. Save plan
5. Execute the current deterministic demo experiment layer
6. Generate validation outputs
7. Synthesize report
8. Save outputs under the selected project workspace

## Planner fallback sequence

1. Try live planner if requested
2. If live planner fails, inspect fallback policy
3. If policy is `ask`, prompt the user
4. If approved, fall back to stub planner
5. Parse and save the resulting plan
