from __future__ import annotations

from pathlib import Path

import yaml
from claude_agent_sdk import AssistantMessage, TextBlock, query

from hr_autoresearch.sdk.options import build_sdk_options


def _extract_candidate_paths_from_context(context: str) -> list[dict[str, str]]:
    marker = "Candidate Paths:"
    if marker not in context:
        return []
    lines = context.split(marker, 1)[1].splitlines()
    paths: list[dict[str, str]] = []
    path_id_map = {
        "jd_pbc_alignment": "path_hr_alignment",
        "skill_overlap": "path_hr_overlap",
        "org_network": "path_hr_network",
    }
    representation_map = {
        "jd_pbc_alignment": "feature_view",
        "skill_overlap": "feature_view",
        "org_network": "network_view",
    }
    collecting = False
    for line in lines:
        stripped = line.strip()
        if not stripped:
            if collecting:
                break
            continue
        if stripped.endswith(":") and not stripped.startswith("- "):
            if collecting:
                break
            continue
        if not stripped.startswith("- "):
            if collecting:
                break
            continue
        collecting = True
        body = stripped[2:]
        if ":" not in body:
            continue
        theme, hypothesis = body.split(":", 1)
        theme = theme.strip()
        hypothesis = hypothesis.strip()
        paths.append(
            {
                "path_id": path_id_map.get(theme, f"path_{theme}"),
                "theme": theme,
                "representation": representation_map.get(theme, "feature_view"),
                "hypothesis": hypothesis,
                "estimated_value": "medium",
                "estimated_cost": "medium",
            }
        )
    return paths


class StubPlannerService:
    def generate_plan_text(self, goal: str, context: str, cwd: str | Path) -> str:
        candidate_paths = _extract_candidate_paths_from_context(context)
        recommended_execution_order = [path["theme"] for path in candidate_paths]
        payload = {
            "plan_id": "plan_stub",
            "goal": goal,
            "questions": [goal],
            "data_sources": [],
            "candidate_paths": candidate_paths,
            "recommended_execution_order": recommended_execution_order,
            "spawn_plan": {
                "fixed_agents": ["research-planner"],
                "dynamic_agents": [],
            },
        }
        yaml_block = yaml.safe_dump(payload, sort_keys=False, allow_unicode=True).strip()
        return f"Planning summary: local stub planner used.\n\n```yaml\n{yaml_block}\n```"


class LivePlannerService:
    async def generate_plan_text_async(self, goal: str, context: str, cwd: str | Path) -> str:
        options = build_sdk_options(cwd=Path(cwd), max_turns=1)
        prompt = (
            "Use the research-planner agent. "
            "Return a short planning summary followed by a single YAML ResearchPlan block.\n\n"
            f"Goal:\n{goal}\n\n"
            f"Context:\n{context}"
        )
        chunks: list[str] = []
        async for message in query(prompt=prompt, options=options):
            if isinstance(message, AssistantMessage):
                for block in message.content:
                    if isinstance(block, TextBlock):
                        chunks.append(block.text)
        return "\n".join(chunks).strip()

    def generate_plan_text(self, goal: str, context: str, cwd: str | Path) -> str:
        import anyio

        return anyio.run(self.generate_plan_text_async, goal, context, cwd)


class PlanningClient:
    def __init__(self, mode: str = "stub") -> None:
        self.mode = mode
        self.service = LivePlannerService() if mode == "live" else StubPlannerService()

    def generate_plan_text(self, goal: str, context: str, cwd: str | Path) -> str:
        return self.service.generate_plan_text(goal=goal, context=context, cwd=cwd)
