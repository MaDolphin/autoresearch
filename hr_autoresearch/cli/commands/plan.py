from __future__ import annotations

from pathlib import Path

import typer

from hr_autoresearch.core.paths import WorkspacePaths
from hr_autoresearch.orchestration.planner import create_plan, save_plan
from hr_autoresearch.profiling.scanner import scan_data_dir


def plan_command(
    workspace: Path = typer.Option(..., file_okay=False, dir_okay=True),
    data: Path = typer.Option(..., file_okay=False, dir_okay=True),
    goal: str = typer.Option(...),
) -> None:
    paths = WorkspacePaths.from_root(workspace)
    paths.create()
    profile = scan_data_dir(data)
    plan = create_plan(goal=goal, profile=profile, workspace=workspace)
    plan_path = save_plan(plan, paths.plans_dir)
    typer.echo(f"Plan saved to {plan_path}")
