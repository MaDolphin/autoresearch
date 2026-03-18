# Framework Overview

## What this framework is

The Data Research Framework is a reusable auto research framework built around a simple loop:

1. **Research** — understand a goal and propose candidate paths
2. **Experiment** — test one or more paths using structured runs
3. **Report** — summarize evidence, limits, and next steps

The framework is validated first with an HR adapter and sample data, but it is not limited to HR. HR is the first domain adapter, not the framework boundary.

## What problem it solves

Many real projects start with messy, incomplete, heterogeneous source material:

- spreadsheets
- documents
- markdown notes
- communication exports
- partial records
- mismatched coverage across sources

This framework provides a consistent way to:

- inspect source-data
- decide what is researchable
- structure experiments
- preserve reusable artifacts
- produce traceable reports

## Core mental model

### ResearchPlan
A plan for what the system should investigate next.

### ExperimentManifest
A record of one experiment: question, hypothesis, representation, evidence, outputs, and decision.

### Artifact
A reusable output from one or more experiments.

### SynthesisReport
A user-facing summary built from evidence rather than guesswork.

### DomainAdapter
A thin layer that maps domain-specific data and terminology into generic framework concepts.

### Specialist agent
A role-oriented agent used to carry out part of a research path.

## Framework core vs domain adapters

### Framework core owns
- profiling
- protocol models
- planner orchestration
- experiment execution flow
- artifact registration
- report synthesis

### Domain adapters own
- source-family detection
- domain path proposal
- specialist spec generation
- domain assumptions and wording

## Why `source-data` exists in this repo

The bundled `source-data` is a validation input for framework design. It helps expose real-world problems such as:

- missing coverage between sources
- inconsistent naming
- mixed file formats
- domain-specific phrasing

It is not the definition of the framework and should not be confused with the framework's long-term scope.

## Current state

The framework currently supports:

- CLI-driven workspace setup
- profiling
- planning
- stub and live planner modes
- adapter-aware planning context
- filesystem-backed artifacts and reports
- HR as the first adapter

The framework does **not** yet fully execute real specialist experiments end-to-end.
