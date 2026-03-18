from __future__ import annotations

from pathlib import Path

import typer

from hr_autoresearch.artifacts.registry import ArtifactRegistry
from hr_autoresearch.core.paths import WorkspacePaths

app = typer.Typer(help="Browse registered artifacts")


@app.command("list")
def list_artifacts(workspace: Path = typer.Option(Path('.'), file_okay=False, dir_okay=True)) -> None:
    paths = WorkspacePaths.from_root(workspace)
    registry = ArtifactRegistry(paths.state_dir / "artifacts.yaml")
    entries = registry.list()
    if not entries:
        typer.echo("No artifacts registered")
        return
    for entry in entries:
        typer.echo(f"{entry.artifact_id}\t{entry.name}\t{entry.status}")


@app.command("show")
def show_artifact(
    artifact_id: str,
    workspace: Path = typer.Option(Path('.'), file_okay=False, dir_okay=True),
) -> None:
    paths = WorkspacePaths.from_root(workspace)
    registry = ArtifactRegistry(paths.state_dir / "artifacts.yaml")
    entry = registry.get(artifact_id)
    typer.echo(entry.model_dump_json(indent=2))
