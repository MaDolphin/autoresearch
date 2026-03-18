from __future__ import annotations

from pathlib import Path
from typing import Any

from hr_autoresearch.artifacts.registry import ArtifactRegistry
from hr_autoresearch.profiling.scanner import ProfileSummary
from hr_autoresearch.utils.yaml_io import read_yaml


def _summarize_recent_plans(workspace: Path, limit: int = 3) -> list[str]:
    plans_dir = workspace / "plans"
    if not plans_dir.exists():
        return []
    lines: list[str] = []
    for path in sorted(plans_dir.glob("plan_*.yaml"), reverse=True)[:limit]:
        payload = read_yaml(path) or {}
        goal = payload.get("goal", "<unknown>")
        lines.append(f"- {path.name}: {goal}")
    return lines


def _summarize_artifacts(workspace: Path, limit: int = 5) -> list[str]:
    registry = ArtifactRegistry(workspace / ".hr-research" / "artifacts.yaml")
    lines: list[str] = []
    for entry in registry.list()[:limit]:
        lines.append(f"- {entry.artifact_id}: {entry.type} {entry.name} ({entry.status})")
    return lines


def build_planner_context(
    workspace: str | Path,
    goal: str,
    profile: ProfileSummary,
    adapter: Any | None = None,
) -> str:
    root = Path(workspace)
    lines = [f"Goal: {goal}"]

    if adapter is not None:
        lines.extend(["", f"Domain Adapter: {getattr(adapter, 'name', 'unknown')}"])
        try:
            detected = adapter.detect_sources(profile)
        except Exception:
            detected = {}
        if detected:
            lines.append("Detected Source Buckets:")
            for key, values in detected.items():
                lines.append(f"- {key}: {len(values)} files")
        try:
            candidate_paths = adapter.propose_paths(goal, profile)
        except Exception:
            candidate_paths = []
        if candidate_paths:
            lines.append("Candidate Paths:")
            for path in candidate_paths:
                lines.append(f"- {path.theme}: {path.hypothesis}")

    lines.extend(
        [
            "",
            "Profile Summary:",
            f"- Root: {profile.root}",
            f"- Total files: {profile.total_files}",
            f"- Supported files: {profile.supported_files}",
            f"- File types: {', '.join(profile.file_types) if profile.file_types else 'none'}",
        ]
    )
    if profile.files:
        lines.append("- Example files:")
        lines.extend(f"  - {path}" for path in profile.files[:10])

    recent_plans = _summarize_recent_plans(root)
    if recent_plans:
        lines.extend(["", "Existing Plans:"])
        lines.extend(recent_plans)

    artifacts = _summarize_artifacts(root)
    if artifacts:
        lines.extend(["", "Existing Artifacts:"])
        lines.extend(artifacts)

    return "\n".join(lines)
