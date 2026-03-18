from __future__ import annotations

from hr_autoresearch.protocols.artifact import ArtifactEntry
from hr_autoresearch.protocols.experiment import ExperimentManifest
from hr_autoresearch.protocols.plan import ResearchPlan
from hr_autoresearch.protocols.report import SynthesisReport
from hr_autoresearch.protocols.validation import ValidationReport
from hr_autoresearch.utils.ids import make_id


def synthesize_report(
    goal: str,
    manifests: list[ExperimentManifest],
    artifacts: list[ArtifactEntry],
    plan: ResearchPlan | None = None,
    validations: list[ValidationReport] | None = None,
) -> SynthesisReport:
    findings: list[str] = []
    experiment_summaries: dict[str, list[str]] = {}
    confidence_summary: dict[str, list[str]] = {}
    open_questions: list[str] = []

    for manifest in manifests:
        findings.extend(manifest.evidence.key_findings)
        experiment_summaries[manifest.theme] = manifest.evidence.key_findings or ["No key findings recorded yet."]
        confidence_summary.setdefault(manifest.confidence or "unknown", []).append(manifest.theme)
        open_questions.extend(manifest.limitations)

    if not findings:
        findings = ["No key findings recorded yet."]

    validation_summaries: dict[str, list[str]] = {}
    recommended_next_steps: list[str] = []
    if validations:
        for report in validations:
            validation_summaries[report.target_id] = [
                report.summary or f"Validation verdict: {report.verdict}",
                *[
                    f"{check.name}: {'pass' if check.passed else 'fail'} - {check.details or ''}".strip()
                    for check in report.checks
                ],
            ]
            if report.verdict != "supported":
                recommended_next_steps.append(f"Review and strengthen path for {report.target_id}.")

    plan_summary: list[str] = []
    if plan is not None:
        ordered = ", ".join(plan.recommended_execution_order) if plan.recommended_execution_order else "none"
        plan_summary = [
            f"Plan ID: {plan.plan_id}",
            f"Candidate paths: {len(plan.candidate_paths)}",
            f"Recommended execution order: {ordered}",
        ]

    return SynthesisReport(
        report_id=make_id("report"),
        goal=goal,
        plan_id=plan.plan_id if plan is not None else None,
        plan_summary=plan_summary,
        executed_experiments=[manifest.experiment_id for manifest in manifests],
        experiment_summaries=experiment_summaries,
        validation_summaries=validation_summaries,
        core_findings=findings,
        supporting_artifacts=[artifact.path for artifact in artifacts],
        confidence_summary=confidence_summary,
        open_questions=open_questions,
        recommended_next_steps=recommended_next_steps,
    )
