from __future__ import annotations

from pathlib import Path

from claude_agent_sdk import AssistantMessage, TextBlock, query

from hr_autoresearch.sdk.options import build_sdk_options


class StubPlannerService:
    def generate_plan_text(self, goal: str, context: str, cwd: str | Path) -> str:
        return f'''Planning summary: local stub planner used.\n\n```yaml
plan_id: plan_stub
goal: {goal!r}
questions:
  - {goal!r}
data_sources: []
candidate_paths: []
recommended_execution_order: []
spawn_plan:
  fixed_agents:
    - research-planner
  dynamic_agents: []
```'''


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
