from __future__ import annotations

from pathlib import Path

import typer

from data_research.artifacts.registry import ArtifactRegistry
from data_research.core.paths import WorkspacePaths
from data_research.domains.registry import build_default_registry
from data_research.orchestration.demo_executor import execute_demo_paths
from data_research.orchestration.planner import create_plan, save_plan
from data_research.orchestration.runner import register_manifest_artifacts, save_experiment_manifest, save_validation_report
from data_research.orchestration.synthesizer import synthesize_report
from data_research.orchestration.validator import validate_demo_results
from data_research.profiling.scanner import scan_data_dir
from data_research.reports.writer import write_report_markdown
from data_research.utils.yaml_io import write_yaml


def run_command(
    data: Path = typer.Option(..., file_okay=False, dir_okay=True),
    goal: str = typer.Option(...),
    workspace: Path = typer.Option(Path('.'), file_okay=False, dir_okay=True),
    domain: str | None = typer.Option(None, help="Domain adapter name"),
) -> None:
    paths = WorkspacePaths.from_root(workspace)
    paths.create()

    profile = scan_data_dir(data)
    write_yaml(paths.state_dir / "profile.yaml", profile.model_dump())

    adapter = None
    if domain:
        adapter = build_default_registry().get(domain)

    plan, summary = create_plan(goal=goal, profile=profile, workspace=workspace, adapter=adapter)
    save_plan(plan, paths.plans_dir)
    if summary:
        typer.echo(summary)

    registry = ArtifactRegistry(paths.state_dir / "artifacts.yaml")

    manifests = execute_demo_paths(goal=goal, profile=profile, adapter=adapter) if adapter is not None else []
    for manifest in manifests:
        save_experiment_manifest(manifest, paths.experiments_dir)
        register_manifest_artifacts(registry, manifest)

    validations = validate_demo_results(manifests) if manifests else []
    for validation in validations:
        save_validation_report(validation, paths.validations_dir)

    report = synthesize_report(
        goal=goal,
        manifests=manifests,
        artifacts=registry.list(),
        plan=plan,
        validations=validations,
    )
    report_path = write_report_markdown(paths.reports_dir, report)

    typer.echo(f"Run complete. Report: {report_path}")
