from __future__ import annotations

from claude_agent_sdk import AgentDefinition


def build_agent_map(fixed_agents: dict[str, AgentDefinition], dynamic_agents: dict[str, AgentDefinition]) -> dict[str, AgentDefinition]:
    merged = dict(fixed_agents)
    merged.update(dynamic_agents)
    return merged
