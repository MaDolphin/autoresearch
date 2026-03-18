from __future__ import annotations

from pathlib import Path

import typer

from data_research.core.config import write_default_config
from data_research.core.paths import WorkspacePaths


def init_command(workspace: Path = typer.Option(..., file_okay=False, dir_okay=True)) -> None:
    paths = WorkspacePaths.from_root(workspace)
    paths.create()
    config_path = write_default_config(paths.root)
    typer.echo(f"Initialized Data Research Framework workspace at {paths.root}")
    typer.echo(f"Config: {config_path}")
