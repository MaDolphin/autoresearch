from __future__ import annotations

from pathlib import Path

import yaml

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


def create_plan(goal: str, profile: ProfileSummary, workspace: str | Path) -> ResearchPlan:
    client = PlanningClient()
    raw_text = client.generate_plan_text(goal=goal, profile=profile, cwd=workspace)
    plan = parse_plan_manifest(raw_text)
    if plan.plan_id == "plan_stub":
        plan = plan.model_copy(update={"plan_id": make_id("plan")})
    return plan


def save_plan(plan: ResearchPlan, plans_dir: str | Path) -> Path:
    path = Path(plans_dir) / f"{plan.plan_id}.yaml"
    return write_yaml(path, plan.model_dump())
