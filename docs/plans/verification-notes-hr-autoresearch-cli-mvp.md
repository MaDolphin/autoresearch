# Data Research Framework Verification Notes

## Verification performed

- Targeted pytest suite for the CLI MVP skeleton
- Smoke CLI flow using a temporary workspace and sample markdown input
- Manual inspection of generated workspace files
- Manual review of the framework documentation set

## Verified behaviors

- Package imports succeed from source tree
- Protocol models round-trip with Pydantic
- Artifact registry persists YAML-backed entries
- `hr-research init` creates workspace directories and `research.yaml`
- `hr-research profile` scans supported files and writes profile outputs
- `hr-research plan` writes a plan manifest file
- Fixed Claude SDK agent definitions are created
- Dynamic specialist factory creates theme-specific agents
- Experiment manifests parse from YAML blocks
- Keep-worthy experiment outputs register into artifact registry
- Report markdown files are written
- `hr-research run` produces a report path
- `hr-research artifacts list` works with an empty registry
- Framework/adapters boundary is documented
- User, developer, adapter, and model/agent integration manuals exist under `docs/`

## Known limitations in MVP

- `run` currently synthesizes a report without executing real specialist experiments
- Dynamic sub-agents are generated but not yet invoked through a full orchestration loop
- Email ingestion is not implemented; MVP assumes email/meeting content is pre-exported as supported files
- DOCX/XLSX parsing is only represented at scan/profile level; rich field extraction is not implemented yet
- Artifact registration currently derives metadata from manifest outputs and does not validate file existence
- Execution is sequential only; no parallel sub-agent dispatch yet
- No graph database, vector store, or durable session database integration yet
- Local development was verified on macOS using direct pip installs for CLI dependencies because the original repo's CUDA torch setup is not compatible with this machine

## Live planner follow-up notes

- Planner mode is configurable through `research.yaml` and overridable with `--planner-mode`.
- Default planner mode remains `stub` for local usability.
- Live mode requires a working Claude Agent SDK environment plus valid Claude authentication.
- Current live planner path is intentionally narrow: one planning turn using the fixed `research-planner` agent, returning summary text plus a YAML `ResearchPlan` block.
- On live planner failure, fallback behavior is governed by `planner.fallback_on_error`; `ask` prompts before using the stub planner.

## Framework vs adapter boundary notes

- Framework core remains responsible for research / experiment / report orchestration, protocol models, artifact handling, planner execution, and reporting.
- Domain adapters are the place for source detection, domain path proposal, and specialist-spec generation.
- The HR adapter is intentionally thin and serves as the first validation target for the framework, not as the final product boundary.
- Coverage mismatch concepts such as `missing_right_source` are modeled generically so other domains can reuse them.

## Documentation set

- `README.md`
- `docs/README.md`
- `docs/overview.md`
- `docs/user-guide.md`
- `docs/developer-guide.md`
- `docs/adapters.md`
- `docs/models-and-agents.md`
- `docs/cli-reference.md`
- `docs/architecture.md`

## Recommended next implementation steps

1. Exercise the live planner path in an authenticated environment and tighten prompt/output validation
2. Make planner output consume adapter-proposed candidate paths instead of the current generic stub plan body
3. Add structured specialist execution and YAML manifest extraction from agent output
4. Expand file loaders for Markdown, DOCX, XLSX, CSV, and text samples into normalized document views
5. Add integration tests around real plan/run flows with deterministic stubs and mocked live failures
mples into normalized document views
5. Add integration tests around real plan/run flows with deterministic stubs and mocked live failures
