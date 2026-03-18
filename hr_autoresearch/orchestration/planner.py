from __future__ import annotations

from pathlib import Path
from typing import Any

import yaml

from hr_autoresearch.orchestration.planner_context import build_planner_context
from hr_autoresearch.protocols.plan import ResearchPlan
from hr_autoresearch.profiling.scanner import ProfileSummary
from hr_autoresearch.sdk.client import PlanningClient
from hr_autoresearch.utils.ids import make_id
from hr_autoresearch.utils.yaml_io import write_yaml

YAML_MARKER = "```yaml"


def extract_planner_summary(text: str) -> str:
    if YAML_MARKER not in text:
        return text.strip()
    return text.split(YAML_MARKER, 1)[0].strip()


def parse_plan_manifest(text: str) -> ResearchPlan:
    if YAML_MARKER not in text:
        raise ValueError("Planner output did not contain a YAML block")
    start = text.index(YAML_MARKER) + len(YAML_MARKER)
    end = text.index("```", start)
    payload = yaml.safe_load(text[start:end].strip())
    return ResearchPlan(**payload)


def should_fallback_to_stub(policy: str) -> bool:
    if policy == "always":
        return True
    if policy == "never":
        return False
    response = input("Live planner failed. Fall back to stub planner? [y/N] ")
    return response.strip().lower() in {"y", "yes"}


def create_plan(
    goal: str,
    profile: ProfileSummary,
    workspace: str | Path,
    mode: str = "stub",
    fallback_policy: str = "ask",
    adapter: Any | None = None,
) -> tuple[ResearchPlan, str]:
    context = build_planner_context(workspace=workspace, goal=goal, profile=profile, adapter=adapter)

    try:
        raw_text = PlanningClient(mode=mode).generate_plan_text(goal=goal, context=context, cwd=workspace)
    except Exception as exc:
        if mode == "live" and should_fallback_to_stub(fallback_policy):
            raw_text = PlanningClient(mode="stub").generate_plan_text(goal=goal, context=context, cwd=workspace)
        else:
            raise RuntimeError(f"Planner failed in {mode} mode") from exc

    plan = parse_plan_manifest(raw_text)
    if plan.plan_id == "plan_stub":
        plan = plan.model_copy(update={"plan_id": make_id("plan")})
    return plan, extract_planner_summary(raw_text)


def save_plan(plan: ResearchPlan, plans_dir: str | Path) -> Path:
    path = Path(plans_dir) / f"{plan.plan_id}.yaml"
    return write_yaml(path, plan.model_dump())
