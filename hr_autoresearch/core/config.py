from __future__ import annotations

from pathlib import Path

from hr_autoresearch.utils.yaml_io import write_yaml


def write_default_config(workspace: str | Path) -> Path:
    root = Path(workspace)
    return write_yaml(
        root / "research.yaml",
        {
            "workspace": str(root),
            "data_dir": "./data",
            "sdk": {"model": "sonnet", "max_turns": 12},
            "policies": {"max_dynamic_agents": 4, "require_manifest": True},
        },
    )
