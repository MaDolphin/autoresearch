from __future__ import annotations

from hr_autoresearch.protocols.report import SynthesisReport


def render_report(report: SynthesisReport) -> str:
    lines = [
        f"# {report.report_id}",
        "",
        f"**Goal:** {report.goal}",
    ]
    if report.plan_id:
        lines.extend(["", f"**Plan ID:** {report.plan_id}"])
    if report.plan_summary:
        lines.extend(["", "## Plan Summary"])
        lines.extend(f"- {item}" for item in report.plan_summary)
    lines.extend(["", "## Core Findings"])
    lines.extend(f"- {item}" for item in report.core_findings)
    lines.extend(["", "## Executed Experiments"])
    lines.extend(f"- {item}" for item in report.executed_experiments)
    if report.experiment_summaries:
        lines.extend(["", "## Experiments"])
        for theme, items in report.experiment_summaries.items():
            lines.extend(["", f"### {theme}"])
            lines.extend(f"- {item}" for item in items)
    if report.validation_summaries:
        lines.extend(["", "## Validation"])
        for target_id, items in report.validation_summaries.items():
            lines.extend(["", f"### {target_id}"])
            lines.extend(f"- {item}" for item in items)
    if report.open_questions:
        lines.extend(["", "## Open Questions"])
        lines.extend(f"- {item}" for item in report.open_questions)
    if report.recommended_next_steps:
        lines.extend(["", "## Next Steps"])
        lines.extend(f"- {item}" for item in report.recommended_next_steps)
    return "\n".join(lines)
