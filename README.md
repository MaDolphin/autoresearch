# Data Research Framework

CLI-first framework for goal-driven data research, validated first with an HR adapter and sample data.

## What it does

This project turns heterogeneous source material into a reusable research workflow:

- profile raw files such as Excel, Word, Markdown, and text exports
- generate a research plan from a user goal
- route domain-specific logic through thin adapters instead of hardcoding it into framework core
- run structured experiments over candidate directions
- validate findings explicitly
- save artifacts, manifests, validations, and synthesized reports

## Core loop

The framework is organized around three concepts:

1. **Research** — propose what to investigate
2. **Experiment** — test a candidate path with structured outputs
3. **Report** — summarize evidence, limits, validation, and next steps

## Naming note

The current repository, package, and legacy CLI names still reflect an earlier HR-focused validation phase (`hr_autoresearch`, `hr-research`). In the documentation, the framework itself is described generically as the **Data Research Framework**. HR should be understood as the first adapter/example, not the product boundary.

## Repository layout note

Historical files from the original autoresearch training experiment are preserved under `archive/legacy-autoresearch/`. They are retained for reference only and are not part of the active framework runtime.

## Documentation

- [docs/README.md](docs/README.md) — documentation index
- [docs/overview.md](docs/overview.md) — framework overview
- [docs/user-guide.md](docs/user-guide.md) — how to use the framework
- [docs/demo-runbook.md](docs/demo-runbook.md) — blackbox demo walkthrough using the HR sample adapter
- [docs/developer-guide.md](docs/developer-guide.md) — how to extend the codebase
- [docs/adapters.md](docs/adapters.md) — how to write domain adapters
- [docs/models-and-agents.md](docs/models-and-agents.md) — how to connect different agents, CLIs, and model backends
- [docs/cli-reference.md](docs/cli-reference.md) — command reference
- [docs/architecture.md](docs/architecture.md) — architecture reference

## Primary CLI commands

- `data-research init`
- `data-research profile`
- `data-research plan`
- `data-research run`
- `data-research artifacts list`
- `data-research artifacts show`

Legacy compatibility commands remain available under `hr-research`.

## Quickstart

```bash
data-research init --workspace ./demo
data-research profile --workspace ./demo --data ./data
data-research plan --workspace ./demo --data ./data --goal "Analyze alignment" --planner-mode stub
data-research run --workspace ./demo --data ./data --goal "Analyze alignment"
data-research artifacts list --workspace ./demo
```

## Blackbox demo status

The framework now supports a repeatable blackbox demo loop with:

- plan generation
- deterministic multi-path demo execution
- explicit validation outputs
- synthesized report generation

The first sample demo uses the HR adapter with these paths:

- `jd_pbc_alignment`
- `skill_overlap`
- `org_network`

See [docs/demo-runbook.md](docs/demo-runbook.md) for the recommended demo flow.

## Planner modes

- Default mode is `stub` so the CLI remains usable without Claude credentials.
- Use `--planner-mode live` or set `planner.mode: live` in `research.yaml` to invoke the Claude Agent SDK-backed `research-planner` agent.
- If live planning fails, fallback behavior is controlled by `planner.fallback_on_error`.

## Framework and adapter boundaries

Framework core owns:
- profiling
- research / experiment / report / validation protocols
- planner orchestration
- deterministic demo execution flow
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
- Demo experiment execution is deterministic MVP logic, not yet full specialist-agent execution.
- The current code naming is still HR-flavored even though the framework scope is broader.
- Rich extraction from Excel, Word, email, and meeting records is not implemented yet.
- Artifact storage is filesystem-backed and intentionally lightweight for the MVP.
- The original repository's CUDA Torch environment is not used for this CLI-first MVP on macOS.
