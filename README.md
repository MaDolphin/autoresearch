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

## Status

This repository is being repurposed from the original GPU-focused autoresearch prototype into an HR data autoresearch orchestrator.
