# Models and Agents Guide

## Core idea

The Data Research Framework should not be tied permanently to one model, one agent host, or one CLI shell.

Today it includes Claude Agent SDK integration because that is the first implementation path. But the framework concept is broader:

- framework logic
- agent/runtime glue
- model/backend choice

should remain separable.

## Current integration pattern

Today the framework uses:

- fixed agents such as `research-planner`
- dynamic specialist specs
- Claude Agent SDK-backed planner services
- stub planner mode for local/offline usage

## What is framework logic vs integration glue

### Framework logic
- planning contracts
- experiment contracts
- artifact registration
- report synthesis
- adapter boundary

### Integration glue
- Claude Agent SDK query calls
- prompt templates for fixed roles
- runtime-specific options and tool permissions

## Using different Claude models

The current implementation can be extended by changing SDK options and configuration such as:

- planner model
- specialist model
- max turns
- allowed tools

This should remain a runtime concern, not a framework core concern.

## Using different AI agent hosts or CLI tools

The framework can also be adapted to other execution hosts, for example:

- another coding agent CLI
- a custom orchestration service
- a hosted assistant wrapper

To do that cleanly, preserve these contracts:

- plan in → `ResearchPlan` out
- experiment in → `ExperimentManifest` out
- artifacts registered through framework registry
- final output through `SynthesisReport`

## Using different LLM backends

A future integration might swap or add:

- different Claude models
- OpenAI-compatible backends
- local models
- custom provider wrappers

The safest way is to isolate backend-specific code inside the SDK/runtime integration layer while keeping protocol and adapter layers unchanged.

## Practical recommendation

Treat the LLM or agent host as replaceable infrastructure. Treat the research / experiment / report protocol as the stable product core.
