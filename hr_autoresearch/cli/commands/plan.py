from __future__ import annotations

from pathlib import Path

import typer

from hr_autoresearch.core.config import load_config, resolve_planner_mode
from hr_autoresearch.core.paths import WorkspacePaths
from hr_autoresearch.domains.registry import build_default_registry
from hr_autoresearch.orchestration.planner import create_plan, save_plan
from hr_autoresearch.profiling.scanner import scan_data_dir


def plan_command(
    workspace: Path = typer.Option(..., file_okay=False, dir_okay=True),
    data: Path = typer.Option(..., file_okay=False, dir_okay=True),
    goal: str = typer.Option(...),
    planner_mode: str | None = typer.Option(None, help="Override planner mode: live or stub"),
    domain: str | None = typer.Option(None, help="Domain adapter name"),
) -> None:
    paths = WorkspacePaths.from_root(workspace)
    paths.create()
    profile = scan_data_dir(data)
    config = load_config(workspace)
    mode = resolve_planner_mode(config, cli_mode=planner_mode)
    fallback_policy = config.get("planner", {}).get("fallback_on_error", "ask")

    adapter = None
    if domain:
        adapter = build_default_registry().get(domain)

    plan, summary = create_plan(
        goal=goal,
        profile=profile,
        workspace=workspace,
        mode=mode,
        fallback_policy=fallback_policy,
        adapter=adapter,
    )
    plan_path = save_plan(plan, paths.plans_dir)
    if summary:
        typer.echo(summary)
    typer.echo(f"Plan saved to {plan_path}")
