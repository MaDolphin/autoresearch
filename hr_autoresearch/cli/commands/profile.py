from __future__ import annotations

from pathlib import Path

import typer

from hr_autoresearch.core.paths import WorkspacePaths
from hr_autoresearch.profiling.scanner import scan_data_dir
from hr_autoresearch.profiling.summarizer import profile_to_markdown
from hr_autoresearch.utils.yaml_io import write_yaml


def profile_command(
    workspace: Path = typer.Option(..., file_okay=False, dir_okay=True),
    data: Path = typer.Option(..., file_okay=False, dir_okay=True),
) -> None:
    paths = WorkspacePaths.from_root(workspace)
    paths.create()
    summary = scan_data_dir(data)
    write_yaml(paths.state_dir / "profile.yaml", summary.model_dump())
    (paths.reports_dir / "profile.md").write_text(profile_to_markdown(summary), encoding="utf-8")
    typer.echo(f"Profile saved to {paths.state_dir / 'profile.yaml'}")
