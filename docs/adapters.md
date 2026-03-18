# Domain Adapter Guide

## Why adapters exist

Adapters prevent the framework from being hardcoded to a single domain.

Framework core should not know domain-specific assumptions such as:
- what counts as a source family
- how to phrase domain paths
- which specialist roles make sense

Adapters handle those concerns.

## Adapter location

New adapters should live under:
- `data_research/domains/<new-domain>/`

The current HR adapter lives under:
- `data_research/domains/hr/`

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

## HR as the first example adapter

The current HR adapter demonstrates:
- JD source detection
- PBC workbook detection
- path proposal for:
  - `jd_pbc_alignment`
  - `skill_overlap`
  - `org_network`
- specialist spec generation for those paths
