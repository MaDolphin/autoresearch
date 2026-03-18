from __future__ import annotations

from pathlib import Path

from hr_autoresearch.protocols.report import SynthesisReport
from hr_autoresearch.reports.templates import render_report


def write_report_markdown(reports_dir: str | Path, report: SynthesisReport) -> Path:
    root = Path(reports_dir)
    root.mkdir(parents=True, exist_ok=True)
    path = root / f"{report.report_id}.md"
    path.write_text(render_report(report), encoding="utf-8")
    return path
