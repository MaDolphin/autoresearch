from __future__ import annotations

from pathlib import Path

from claude_agent_sdk import AgentDefinition

PROMPTS_DIR = Path(__file__).parent / "prompts"


def _read_prompt(name: str) -> str:
    return (PROMPTS_DIR / name).read_text(encoding="utf-8")


def build_fixed_agents() -> dict[str, AgentDefinition]:
    return {
        "research-planner": AgentDefinition(
            description="Plans research paths and specialist spawn decisions",
            prompt=_read_prompt("research_planner.md"),
            tools=["Read", "Write"],
            model="sonnet",
        ),
        "data-profiler": AgentDefinition(
            description="Profiles input data quality and structure",
            prompt=_read_prompt("data_profiler.md"),
            tools=["Read", "Glob", "Grep"],
            model="sonnet",
        ),
        "representation-builder": AgentDefinition(
            description="Builds reusable intermediate research artifacts",
            prompt=_read_prompt("representation_builder.md"),
            tools=["Read", "Write", "Edit"],
            model="sonnet",
        ),
        "synthesizer": AgentDefinition(
            description="Synthesizes experiment evidence into a final report",
            prompt=_read_prompt("synthesizer.md"),
            tools=["Read", "Write"],
            model="sonnet",
        ),
    }
