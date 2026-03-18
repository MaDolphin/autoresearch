from __future__ import annotations

from pathlib import Path

import yaml

from hr_autoresearch.artifacts.registry import ArtifactRegistry
from hr_autoresearch.protocols.artifact import ArtifactEntry
from hr_autoresearch.protocols.experiment import ExperimentManifest
from hr_autoresearch.protocols.validation import ValidationReport
from hr_autoresearch.utils.ids import make_id
from hr_autoresearch.utils.yaml_io import write_yaml


KEEP_DECISIONS = {"keep_core", "keep_optional", "merge"}


def parse_experiment_manifest(text: str) -> ExperimentManifest:
    marker = "```yaml"
    start = text.index(marker) + len(marker)
    end = text.index("```", start)
    payload = yaml.safe_load(text[start:end].strip())
    return ExperimentManifest(**payload)


def save_experiment_manifest(manifest: ExperimentManifest, experiments_dir: str | Path) -> Path:
    path = Path(experiments_dir) / f"{manifest.experiment_id}.yaml"
    return write_yaml(path, manifest.model_dump())


def save_validation_report(report: ValidationReport, validations_dir: str | Path) -> Path:
    path = Path(validations_dir) / f"{report.target_id}.yaml"
    return write_yaml(path, report.model_dump())


def register_manifest_artifacts(registry: ArtifactRegistry, manifest: ExperimentManifest) -> None:
    if manifest.recommended_decision not in KEEP_DECISIONS:
        return
    for artifact_path in manifest.outputs.artifacts_created:
        registry.add(
            ArtifactEntry(
                artifact_id=make_id("art"),
                name=Path(artifact_path).stem,
                path=artifact_path,
                type=manifest.representation.type,
                created_by_experiment=manifest.experiment_id,
                created_by_agent=manifest.agent_id,
                derived_from_sources=manifest.inputs.sources,
                description=f"Artifact from {manifest.agent_id}",
                status=manifest.recommended_decision,
            )
        )
