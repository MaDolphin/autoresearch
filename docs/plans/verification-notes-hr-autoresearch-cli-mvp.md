# Data Research Framework Verification Notes

## Verification performed

- Targeted pytest suite for the CLI MVP and blackbox demo flow
- Smoke CLI flow using temporary workspaces under `auto-research-project/`
- Real blackbox demo run against the HR sample corpus
- Manual inspection of generated workspace files
- Manual review of the framework documentation set

## Verified behaviors

- The active framework package imports via `data_research`
- CLI commands execute through `data-research`
- Protocol models round-trip with Pydantic
- Validation protocol models round-trip with Pydantic
- `data-research init` creates a workspace under `auto-research-project/<name>/`
- `data-research run` writes plan, experiment, validation, and report outputs in one workflow
- Multi-path experiment and validation outputs persist without ID collisions
- Stub planner can include adapter-derived candidate paths in generated plans

## Repository organization status

- Active framework code lives under `data_research/`
- HR exists only as an adapter under `data_research/domains/hr/`
- Historical non-framework files live under `archive/legacy-autoresearch/`
- Local input data remains under `source-data/` and is ignored by git
- Runtime project outputs are expected under `auto-research-project/<project-name>/`

## Current limitations in MVP

- Demo experiment execution is deterministic MVP logic, not yet full specialist-agent execution
- DOCX/XLSX parsing is still shallow
- Validation remains deterministic rather than semantically rich
- Workspace internal state still uses `.hr-research/` during the current transition phase
