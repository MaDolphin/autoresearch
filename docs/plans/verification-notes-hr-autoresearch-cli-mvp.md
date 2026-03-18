# Data Research Framework Verification Notes

## Verification performed

- Targeted pytest suite for the CLI MVP and blackbox demo flow
- Smoke CLI flow using a temporary workspace and sample files
- Real blackbox demo run against the HR sample corpus
- Manual inspection of generated workspace files
- Manual review of the framework documentation set

## Verified behaviors

- Package imports succeed from source tree
- Generic compatibility package imports succeed via `data_research`
- Legacy package imports still work via `hr_autoresearch`
- Both CLI names are declared in packaging metadata: `data-research` and `hr-research`
- Protocol models round-trip with Pydantic
- Validation protocol models round-trip with Pydantic
- Artifact registry persists YAML-backed entries
- `data-research init` creates workspace directories and `research.yaml`
- `data-research profile` scans supported files and writes profile outputs
- `data-research plan` writes a plan manifest file
- Fixed Claude SDK agent definitions are created
- Dynamic specialist factory creates theme-specific agents
- Deterministic demo executor produces primary and secondary path experiment manifests
- Deterministic validator produces validation reports
- Experiment manifests parse from YAML blocks
- Keep-worthy experiment outputs register into artifact registry
- `data-research run` writes plan, experiment, validation, and report outputs in one workflow
- Multi-path experiment and validation outputs persist without ID collisions
- Stub planner can now include adapter-derived candidate paths in generated plans
- Report markdown files are written
- `data-research artifacts list` works with an empty or populated registry
- Framework/adapters boundary is documented
- User, developer, adapter, model/agent integration, and demo manuals exist under `docs/`

## Real blackbox demo observations

The real HR-backed blackbox demo produced:
- one plan
- two experiment manifests
- two validation reports
- one synthesized report

Observed candidate paths in the verified run:
- `jd_pbc_alignment`
- `skill_overlap`

`org_network` was not proposed in that run because the current HR sample corpus did not expose meeting/email-like source signals through the current detector.

The verified report showed:
- `321` JD sources detected
- `1` PBC source detected
- `1` comparable alignment pair at the current deterministic source-family granularity
- a coarse `skill_overlap` summary over `322` total source candidates

## Known limitations in MVP

- Demo experiment execution is deterministic MVP logic, not yet full specialist-agent execution
- Dynamic sub-agents are generated but not yet invoked through a full orchestration loop
- Email ingestion is not implemented; MVP assumes email/meeting content is pre-exported as supported files
- DOCX/XLSX parsing is only represented at scan/profile level; rich field extraction is not implemented yet
- Artifact registration currently derives metadata from manifest outputs and does not validate file existence
- Execution is sequential only; no parallel sub-agent dispatch yet
- No graph database, vector store, or durable session database integration yet
- Local development was verified on macOS using direct pip installs for CLI dependencies because the original repo's CUDA torch setup is not compatible with this machine
- Workspace state remains under `.hr-research/` for compatibility during naming transition
- Current validation remains shallow and deterministic rather than semantically rich

## Live planner follow-up notes

- Planner mode is configurable through `research.yaml` and overridable with `--planner-mode`.
- Default planner mode remains `stub` for local usability.
- Live mode requires a working Claude Agent SDK environment plus valid Claude authentication.
- Current live planner path is intentionally narrow: one planning turn using the fixed `research-planner` agent, returning summary text plus a YAML `ResearchPlan` block.
- On live planner failure, fallback behavior is governed by `planner.fallback_on_error`; `ask` prompts before using the stub planner.

## Framework vs adapter boundary notes

- Framework core remains responsible for research / experiment / report / validation orchestration, protocol models, artifact handling, planner execution, deterministic demo execution, and reporting.
- Domain adapters are the place for source detection, domain path proposal, and specialist-spec generation.
- The HR adapter is intentionally thin and serves as the first validation target for the framework, not as the final product boundary.
- Coverage mismatch concepts such as `missing_right_source` are modeled generically so other domains can reuse them.

## Documentation set

- `README.md`
- `docs/README.md`
- `docs/overview.md`
- `docs/user-guide.md`
- `docs/demo-runbook.md`
- `docs/developer-guide.md`
- `docs/adapters.md`
- `docs/models-and-agents.md`
- `docs/cli-reference.md`
- `docs/architecture.md`
- `docs/plans/2026-03-18-hr-demo-blackbox-verification.md`

## Recommended next implementation steps

1. Exercise the live planner path in an authenticated environment and tighten prompt/output validation
2. Replace deterministic demo execution path-by-path with richer representation building and specialist execution
3. Expand file loaders for Markdown, DOCX, XLSX, CSV, and text samples into normalized document views
4. Add stronger validation logic beyond source-family and count-based checks
5. Add integration tests around real plan/run flows with deterministic stubs and mocked live failures
