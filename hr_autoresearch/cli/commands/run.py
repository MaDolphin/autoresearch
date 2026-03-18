from __future__ import annotations

from pathlib import Path

import typer

from hr_autoresearch.artifacts.registry import ArtifactRegistry
from hr_autoresearch.core.paths import WorkspacePaths
from hr_autoresearch.domains.registry import build_default_registry
from hr_autoresearch.orchestration.demo_executor import execute_demo_paths
from hr_autoresearch.orchestration.planner import create_plan, save_plan
from hr_autoresearch.orchestration.runner import register_manifest_artifacts, save_experiment_manifest, save_validation_report
from hr_autoresearch.orchestration.synthesizer import synthesize_report
from hr_autoresearch.orchestration.validator import validate_demo_results
from hr_autoresearch.profiling.scanner import scan_data_dir
from hr_autoresearch.reports.writer import write_report_markdown
from hr_autoresearch.utils.yaml_io import write_yaml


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
