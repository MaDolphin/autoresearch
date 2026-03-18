from __future__ import annotations

from hr_autoresearch.protocols.report import SynthesisReport


def render_report(report: SynthesisReport) -> str:
    lines = [
        f"# {report.report_id}",
        "",
        f"**Goal:** {report.goal}",
        "",
        "## Core Findings",
    ]
    lines.extend(f"- {item}" for item in report.core_findings)
    lines.extend(["", "## Executed Experiments"])
    lines.extend(f"- {item}" for item in report.executed_experiments)
    if report.recommended_next_steps:
        lines.extend(["", "## Recommended Next Steps"])
        lines.extend(f"- {item}" for item in report.recommended_next_steps)
    return "\n".join(lines)
