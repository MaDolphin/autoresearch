# Data Research Framework

CLI-first framework for goal-driven data research, validated first with an HR adapter and sample data.

## What it does

This project turns heterogeneous source material into a reusable research workflow:

- profile raw files such as Excel, Word, Markdown, and text exports
- generate a research plan from a user goal
- route domain-specific logic through thin adapters instead of hardcoding it into framework core
- spawn fixed and dynamic Claude SDK agents
- run structured experiments over candidate representations
- save artifacts, manifests, and synthesized reports

## Core loop

The framework is organized around three concepts:

1. **Research** — propose what to investigate
2. **Experiment** — test a candidate path with structured outputs
3. **Report** — summarize evidence, limits, and next steps

## Documentation

- [docs/README.md](docs/README.md) — documentation index
- [docs/overview.md](docs/overview.md) — framework overview
- [docs/user-guide.md](docs/user-guide.md) — how to use the framework
- [docs/developer-guide.md](docs/developer-guide.md) — how to extend the codebase
- [docs/adapters.md](docs/adapters.md) — how to write domain adapters
- [docs/models-and-agents.md](docs/models-and-agents.md) — how to connect different agents, CLIs, and model backends
- [docs/cli-reference.md](docs/cli-reference.md) — command reference
- [docs/architecture.md](docs/architecture.md) — architecture reference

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
hr-research plan --workspace ./demo --data ./data --goal "Analyze alignment" --planner-mode stub
hr-research run --workspace ./demo --data ./data --goal "Analyze alignment"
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

## Integration philosophy

The framework is not tied permanently to one AI agent host or one LLM model. Claude Agent SDK is the current integration path, but the design is intended to support:

- other agent runtimes
- other CLI wrappers
- different LLM backends
- future provider-specific integrations

## Known limitations

- Live planner currently performs a single planning turn only.
- `run` wires the workflow end-to-end but does not yet execute real specialist agent experiments.
- HR is the first adapter/example, not the final scope of the framework.
- Rich extraction from Excel, Word, email, and meeting records is not implemented yet.
- Artifact storage is filesystem-backed and intentionally lightweight for the MVP.
- The original repository's CUDA Torch environment is not used for this CLI-first MVP on macOS.
