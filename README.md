# HR AutoResearch

CLI-first framework for goal-driven HR data research.

## What it does

This project turns heterogeneous HR source material into a research workflow:

- profile raw files such as Excel, Word, Markdown, and text exports
- generate a research plan from a user goal
- spawn fixed and dynamic Claude SDK agents
- run structured experiments over candidate representations
- save artifacts, manifests, and synthesized reports

## MVP commands

- `hr-research init`
- `hr-research profile`
- `hr-research plan`
- `hr-research run`
- `hr-research artifacts list`
- `hr-research artifacts show`

## Quickstart

```bash
hr-research init --workspace ./demo
hr-research profile --workspace ./demo --data ./data
hr-research plan --workspace ./demo --data ./data --goal "Analyze JD/PBC alignment"
hr-research run --workspace ./demo --data ./data --goal "Analyze JD/PBC alignment"
hr-research artifacts list --workspace ./demo
```

## Planner modes

- Default mode is `stub` so the CLI remains usable without Claude credentials.
- Use `--planner-mode live` or set `planner.mode: live` in `research.yaml` to invoke the Claude Agent SDK-backed `research-planner` agent.
- If live planning fails, fallback behavior is controlled by `planner.fallback_on_error`.

## Framework and adapter boundaries

Framework core owns:
- profiling
- research / experiment / report protocols
- planner orchestration
- artifact registration
- report synthesis

Domain adapters own:
- source-family detection
- domain-specific path proposals
- specialist spec generation
- domain wording and assumptions

The bundled `source-data` is used to validate framework behavior against messy, incomplete real-world inputs. It is not the definition of the framework itself.

## Known limitations

- Live planner currently performs a single planning turn only.
- `run` wires the workflow end-to-end but does not yet execute real specialist agent experiments.
- HR is the first adapter, not the final scope of the framework.
- Rich extraction from Excel, Word, email, and meeting records is not implemented yet.
- Artifact storage is filesystem-backed and intentionally lightweight for the MVP.
- The original repository's CUDA Torch environment is not used for this CLI-first MVP on macOS.

## Status

This repository is being repurposed from the original GPU-focused autoresearch prototype into an HR data autoresearch orchestrator.
