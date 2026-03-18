from __future__ import annotations

from hr_autoresearch.protocols.experiment import ExperimentManifest
from hr_autoresearch.protocols.validation import ValidationCheck, ValidationReport


def validate_demo_results(results: list[ExperimentManifest]) -> list[ValidationReport]:
    reports: list[ValidationReport] = []

    for result in results:
        checks = [
            ValidationCheck(
                name="has_evidence",
                passed=bool(result.evidence.key_findings),
                details="Experiment recorded key findings." if result.evidence.key_findings else "No key findings recorded.",
            ),
            ValidationCheck(
                name="has_sources",
                passed=bool(result.inputs.sources),
                details="Experiment used at least one source." if result.inputs.sources else "No sources were used.",
            ),
        ]

        if result.theme == "jd_pbc_alignment":
            comparable = int(result.metrics.get("comparable_source_count", 0))
            checks.append(
                ValidationCheck(
                    name="comparable_pairs_detected",
                    passed=comparable > 0,
                    details=f"Comparable JD/PBC pairs detected: {comparable}.",
                )
            )
        elif result.theme == "org_network":
            signals = int(result.metrics.get("relationship_signal_sources", 0))
            checks.append(
                ValidationCheck(
                    name="relationship_signals_detected",
                    passed=signals > 0,
                    details=f"Relationship-signal sources detected: {signals}.",
                )
            )

        verdict = "supported" if all(check.passed for check in checks) else "partial"
        reports.append(
            ValidationReport(
                target_id=result.experiment_id,
                level="research",
                verdict=verdict,
                checks=checks,
                confidence=result.confidence,
                summary=f"{result.theme} validation verdict: {verdict}",
            )
        )

    return reports
