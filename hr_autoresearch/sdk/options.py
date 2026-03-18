from __future__ import annotations

from pathlib import Path

from claude_agent_sdk import ClaudeAgentOptions

from hr_autoresearch.agents.fixed_agents import build_fixed_agents


def build_sdk_options(cwd: str | Path) -> ClaudeAgentOptions:
    return ClaudeAgentOptions(
        cwd=Path(cwd),
        agents=build_fixed_agents(),
        allowed_tools=["Read", "Write", "Edit", "Bash", "Glob", "Grep"],
    )
