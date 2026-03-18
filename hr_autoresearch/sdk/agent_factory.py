from __future__ import annotations

from claude_agent_sdk import AgentDefinition

from hr_autoresearch.agents.dynamic_templates import build_dynamic_prompt


def build_dynamic_agent(
    name: str,
    theme: str,
    objective: str,
    inputs: list[str],
    preferred_representation: str | None = None,
) -> AgentDefinition:
    description = f"Dynamic specialist for {theme.replace('_', ' ')} analysis"
    prompt = build_dynamic_prompt(
        theme=theme,
        objective=objective,
        inputs=inputs,
        preferred_representation=preferred_representation,
    )
    return AgentDefinition(
        description=description,
        prompt=prompt,
        tools=["Read", "Write", "Edit", "Bash", "Glob", "Grep"],
        model="sonnet",
    )
