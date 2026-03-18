# Domain Adapter Guide

## Why adapters exist

Adapters prevent the framework from being hardcoded to a single domain.

Framework core should not know domain-specific assumptions such as:

- what counts as a source family
- how to phrase domain paths
- which specialist roles make sense

Adapters handle those concerns.

## Adapter contract

A domain adapter should provide:

- `detect_sources(profile)`
- `propose_paths(goal, profile)`
- `build_specialist_specs(paths)`

## Generic matching concepts

The framework models coverage and matching generically. Examples include:

- `matched`
- `missing_left_source`
- `missing_right_source`
- `partial`
- `unmatchable`

This allows the framework to express incomplete source coverage without tying the idea to HR.

## HR as the first example adapter

The current HR adapter demonstrates:

- JD source detection
- PBC workbook detection
- path proposal for:
  - `jd_pbc_alignment`
  - `skill_overlap`
  - `org_network`
- specialist spec generation for those paths

## How to build a new adapter

### Example targets
- finance
- legal documents
- sales operations
- product analytics

### Steps
1. Create `hr_autoresearch/domains/<new-domain>/`
2. Implement an adapter class
3. Detect source families from `ProfileSummary`
4. Propose domain paths in generic `CandidatePath` terms
5. Generate `DynamicAgentSpec` records for those paths
6. Register the adapter in the domain registry

## What should stay out of adapters

Adapters should not own:

- artifact registry mechanics
- planner fallback logic
- CLI command wiring itself
- report file writing
- framework protocol definitions

Those belong in framework core.
