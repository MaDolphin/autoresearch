# CLI Reference

## Naming note

The primary documented CLI name is now `data-research`. The legacy `hr-research` name remains available for compatibility during the naming transition.

## `data-research init`
Initialize a workspace.

```bash
data-research init --workspace ./demo
```

Creates:
- `.hr-research/`
- `plans/`
- `experiments/`
- `validations/`
- `artifacts/`
- `reports/`
- `research.yaml`

## `data-research profile`
Profile input data.

```bash
data-research profile --workspace ./demo --data ./data
```

Outputs:
- `.hr-research/profile.yaml`
- `reports/profile.md`

## `data-research plan`
Create a research plan.

```bash
data-research plan --workspace ./demo --data ./data --goal "Analyze alignment"
```

Important options:
- `--workspace`
- `--data`
- `--goal`
- `--planner-mode live|stub`
- `--domain <name>`

## `data-research run`
Run the current end-to-end workflow.

```bash
data-research run --workspace ./demo --data ./data --goal "Analyze alignment"
```

Important options:
- `--workspace`
- `--data`
- `--goal`
- `--domain`

Current adapter-backed MVP behavior:
- writes a plan
- executes deterministic demo experiments when a domain adapter is selected
- writes experiment manifests
- writes validation reports
- writes a synthesized report

## `data-research artifacts list`
List registered artifacts.

```bash
data-research artifacts list --workspace ./demo
```

## `data-research artifacts show`
Show one artifact entry.

```bash
data-research artifacts show <artifact-id> --workspace ./demo
```

## Notes

- Default planner mode is `stub`
- `live` mode requires a working Claude Agent SDK environment
- The current experiment/validation flow is a deterministic demo MVP, not yet a full specialist-agent execution engine
