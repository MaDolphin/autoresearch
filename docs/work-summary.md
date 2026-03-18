# Work Summary

## Overview

This repository has been advanced from an HR-shaped CLI prototype into a more general **Data Research Framework** with an HR adapter as the first validation domain.

## What changed

### Framework package and repository structure
- the active framework package now lives under `data_research/`
- HR now appears only as a domain adapter under `data_research/domains/hr/`
- framework-created workspaces are standardized under `auto-research-project/<project-name>/`
- local input data remains under `source-data/`
- historical non-framework files are archived under `archive/legacy-autoresearch/`

### Blackbox demo MVP
- the framework supports a demo loop of goal → proposal → experiment → validation → report
- the HR adapter serves as the first sample domain
- a real blackbox demo has been verified against the local HR sample corpus

### Sensitive data handling
- `source-data/` is treated as private local input data and must not be committed
- project workspaces under `auto-research-project/` are framework outputs, not repository-source structure

## Current project state

The most accurate current label is:

> **Data Research Framework — Blackbox Demo MVP Established**

This means:
- the framework boundary is clear
- the adapter model is working
- a real blackbox demo loop exists
- the current execution layer is still deterministic MVP logic, not a full specialist-agent system yet
