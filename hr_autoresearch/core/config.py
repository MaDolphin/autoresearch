from __future__ import annotations

from pathlib import Path
from typing import Any

from hr_autoresearch.utils.yaml_io import read_yaml, write_yaml

DEFAULT_CONFIG: dict[str, Any] = {
    "workspace": ".",
    "data_dir": "./data",
    "planner": {
        "mode": "stub",
        "fallback_on_error": "ask",
        "max_turns": 1,
    },
    "sdk": {"model": "sonnet", "max_turns": 12},
    "policies": {"max_dynamic_agents": 4, "require_manifest": True},
}


def _deep_merge(base: dict[str, Any], override: dict[str, Any]) -> dict[str, Any]:
    merged = dict(base)
    for key, value in override.items():
        if isinstance(value, dict) and isinstance(merged.get(key), dict):
            merged[key] = _deep_merge(merged[key], value)
        else:
            merged[key] = value
    return merged


def write_default_config(workspace: str | Path) -> Path:
    root = Path(workspace)
    config = _deep_merge(DEFAULT_CONFIG, {"workspace": str(root)})
    return write_yaml(root / "research.yaml", config)


def load_config(workspace: str | Path) -> dict[str, Any]:
    root = Path(workspace)
    payload = read_yaml(root / "research.yaml") or {}
    return _deep_merge(DEFAULT_CONFIG, payload)


def resolve_planner_mode(config: dict[str, Any], cli_mode: str | None = None) -> str:
    if cli_mode:
        return cli_mode
    return config.get("planner", {}).get("mode", DEFAULT_CONFIG["planner"]["mode"])
