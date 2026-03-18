# CLI Reference

## `hr-research init`
Initialize a workspace.

```bash
hr-research init --workspace ./demo
```

Creates:
- `.hr-research/`
- `plans/`
- `experiments/`
- `artifacts/`
- `reports/`
- `research.yaml`

## `hr-research profile`
Profile input data.

```bash
hr-research profile --workspace ./demo --data ./data
```

Outputs:
- `.hr-research/profile.yaml`
- `reports/profile.md`

## `hr-research plan`
Create a research plan.

```bash
hr-research plan --workspace ./demo --data ./data --goal "Analyze alignment"
```

Important options:
- `--workspace`
- `--data`
- `--goal`
- `--planner-mode live|stub`
- `--domain <name>`

## `hr-research run`
Run the current end-to-end workflow.

```bash
hr-research run --workspace ./demo --data ./data --goal "Analyze alignment"
```

Important options:
- `--workspace`
- `--data`
- `--goal`
- `--domain`

## `hr-research artifacts list`
List registered artifacts.

```bash
hr-research artifacts list --workspace ./demo
```

## `hr-research artifacts show`
Show one artifact entry.

```bash
hr-research artifacts show <artifact-id> --workspace ./demo
```

## Notes

- Default planner mode is `stub`
- `live` mode requires a working Claude Agent SDK environment
- Current `run` behavior is still an MVP skeleton rather than a full experiment execution engine
