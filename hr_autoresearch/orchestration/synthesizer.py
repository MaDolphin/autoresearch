from __future__ import annotations

from hr_autoresearch.protocols.artifact import ArtifactEntry
from hr_autoresearch.protocols.experiment import ExperimentManifest
from hr_autoresearch.protocols.report import SynthesisReport
from hr_autoresearch.utils.ids import make_id


def synthesize_report(
    goal: str,
    manifests: list[ExperimentManifest],
    artifacts: list[ArtifactEntry],
) -> SynthesisReport:
    findings: list[str] = []
    for manifest in manifests:
        findings.extend(manifest.evidence.key_findings)
    if not findings:
        findings = ["No key findings recorded yet."]

    return SynthesisReport(
        report_id=make_id("report"),
        goal=goal,
        executed_experiments=[manifest.experiment_id for manifest in manifests],
        core_findings=findings,
        supporting_artifacts=[artifact.path for artifact in artifacts],
        confidence_summary={},
        open_questions=[],
        recommended_next_steps=[],
    )
