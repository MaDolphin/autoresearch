from __future__ import annotations

from hr_autoresearch.domains.base import DomainAdapter
from hr_autoresearch.profiling.scanner import ProfileSummary
from hr_autoresearch.protocols.experiment import (
    EvidenceBundle,
    ExperimentInputs,
    ExperimentManifest,
    ExperimentOutputs,
    RepresentationSpec,
    SourceExample,
)
from hr_autoresearch.utils.ids import make_id


def execute_demo_paths(
    goal: str,
    profile: ProfileSummary,
    adapter: DomainAdapter,
    plan_id: str = "demo_plan",
) -> list[ExperimentManifest]:
    sources = adapter.detect_sources(profile)
    paths = adapter.propose_paths(goal, profile)
    manifests: list[ExperimentManifest] = []

    for path in paths:
        if path.theme == "jd_pbc_alignment":
            jd_count = len(sources.get("jd_docs", []))
            pbc_count = len(sources.get("pbc_workbook", []))
            compared = min(jd_count, pbc_count)
            manifests.append(
                ExperimentManifest(
                    experiment_id=make_id("exp"),
                    plan_id=plan_id,
                    agent_id="demo-jd-pbc-alignment",
                    theme=path.theme,
                    question=f"How well do JD and PBC sources align for goal: {goal}?",
                    hypothesis=path.hypothesis,
                    inputs=ExperimentInputs(sources=[*sources.get("jd_docs", []), *sources.get("pbc_workbook", [])]),
                    representation=RepresentationSpec(type=path.representation, name="jd_pbc_alignment_view"),
                    procedure=[
                        "Detect JD and PBC source families.",
                        "Count comparable source buckets.",
                        "Record overlap and missing-source indicators.",
                    ],
                    outputs=ExperimentOutputs(
                        artifacts_created=["artifacts/jd_pbc_alignment_view.yaml"],
                        notes=["Deterministic demo alignment summary generated."],
                        visualizations=[],
                    ),
                    metrics={
                        "jd_source_count": jd_count,
                        "pbc_source_count": pbc_count,
                        "comparable_source_count": compared,
                    },
                    evidence=EvidenceBundle(
                        key_findings=[
                            f"Detected {jd_count} JD sources and {pbc_count} PBC sources.",
                            f"Comparable source families available for {compared} alignment pairs.",
                        ],
                        source_examples=[
                            SourceExample(source_ref=sources["jd_docs"][0], note="Representative JD source"),
                            SourceExample(source_ref=sources["pbc_workbook"][0], note="Representative PBC source"),
                        ] if jd_count and pbc_count else [],
                    ),
                    limitations=[] if compared else ["No comparable JD/PBC source pair was detected."],
                    recommended_decision="keep_core",
                    status="completed" if compared else "partial",
                    confidence="medium" if compared else "low",
                )
            )
        elif path.theme == "skill_overlap":
            jd_count = len(sources.get("jd_docs", []))
            pbc_count = len(sources.get("pbc_workbook", []))
            overlap_candidates = jd_count + pbc_count
            manifests.append(
                ExperimentManifest(
                    experiment_id=make_id("exp"),
                    plan_id=plan_id,
                    agent_id="demo-skill-overlap",
                    theme=path.theme,
                    question=f"What skill overlap signals can be derived for goal: {goal}?",
                    hypothesis=path.hypothesis,
                    inputs=ExperimentInputs(sources=[*sources.get("jd_docs", []), *sources.get("pbc_workbook", [])]),
                    representation=RepresentationSpec(type=path.representation, name="skill_overlap_view"),
                    procedure=[
                        "Use JD and PBC source families as feature candidates.",
                        "Summarize overlap opportunities at a coarse keyword/feature level.",
                    ],
                    outputs=ExperimentOutputs(
                        artifacts_created=["artifacts/skill_overlap_view.yaml"],
                        notes=["Deterministic skill overlap summary generated."],
                        visualizations=[],
                    ),
                    metrics={"overlap_candidate_sources": overlap_candidates},
                    evidence=EvidenceBundle(
                        key_findings=[
                            f"Detected {overlap_candidates} total source candidates for coarse skill-overlap analysis."
                        ],
                        source_examples=[
                            SourceExample(source_ref=sources["jd_docs"][0], note="Representative source for overlap framing")
                        ] if jd_count else [],
                    ),
                    limitations=["This MVP uses coarse source-level overlap rather than normalized skill extraction."],
                    recommended_decision="keep_optional",
                    status="completed" if overlap_candidates else "partial",
                    confidence="low",
                )
            )
        elif path.theme == "org_network":
            relationship_sources = [*sources.get("email_logs", []), *sources.get("meeting_notes", [])]
            manifests.append(
                ExperimentManifest(
                    experiment_id=make_id("exp"),
                    plan_id=plan_id,
                    agent_id="demo-org-network",
                    theme=path.theme,
                    question=f"Is there enough signal to explore organization-network structure for goal: {goal}?",
                    hypothesis=path.hypothesis,
                    inputs=ExperimentInputs(sources=relationship_sources),
                    representation=RepresentationSpec(type=path.representation, name="org_network_view"),
                    procedure=[
                        "Check for meeting and email-like sources.",
                        "Assess whether relationship signals are present for exploratory network analysis.",
                    ],
                    outputs=ExperimentOutputs(
                        artifacts_created=[],
                        notes=["Exploratory feasibility verdict only."],
                        visualizations=[],
                    ),
                    metrics={"relationship_signal_sources": len(relationship_sources)},
                    evidence=EvidenceBundle(
                        key_findings=[
                            f"Detected {len(relationship_sources)} relationship-signal sources for exploratory org-network analysis."
                        ],
                        source_examples=[
                            SourceExample(source_ref=relationship_sources[0], note="Representative relationship-signal source")
                        ] if relationship_sources else [],
                    ),
                    limitations=["This path is exploratory and does not yet build a real interaction graph."],
                    recommended_decision="merge",
                    status="completed" if relationship_sources else "partial",
                    confidence="low",
                )
            )

    return manifests
