from __future__ import annotations

from hr_autoresearch.profiling.scanner import ProfileSummary


def profile_to_markdown(summary: ProfileSummary) -> str:
    lines = [
        "# Data Profile",
        "",
        f"- Root: {summary.root}",
        f"- Total files: {summary.total_files}",
        f"- Supported files: {summary.supported_files}",
        f"- File types: {', '.join(summary.file_types) if summary.file_types else 'none'}",
        "",
        "## Files",
    ]
    lines.extend(f"- {path}" for path in summary.files)
    return "\n".join(lines)
