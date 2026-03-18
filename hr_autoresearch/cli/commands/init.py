from __future__ import annotations

from pathlib import Path

import typer

from hr_autoresearch.core.config import write_default_config
from hr_autoresearch.core.paths import WorkspacePaths


def init_command(workspace: Path = typer.Option(..., file_okay=False, dir_okay=True)) -> None:
    paths = WorkspacePaths.from_root(workspace)
    paths.create()
    config_path = write_default_config(paths.root)
    typer.echo(f"Initialized HR AutoResearch workspace at {paths.root}")
    typer.echo(f"Config: {config_path}")
