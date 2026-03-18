from hr_autoresearch.orchestration.runner import register_manifest_artifacts
from hr_autoresearch.protocols.experiment import (
    EvidenceBundle,
    ExperimentInputs,
    ExperimentManifest,
    ExperimentOutputs,
    RepresentationSpec,
)
from hr_autoresearch.artifacts.registry import ArtifactRegistry


def test_register_manifest_artifacts_adds_keep_core_outputs(tmp_path):
    registry = ArtifactRegistry(tmp_path / "artifacts.yaml")
    manifest = ExperimentManifest(
        experiment_id="exp_1",
        plan_id="plan_1",
        agent_id="alignment-agent",
        theme="jd_pbc_alignment",
        question="q",
        hypothesis="h",
        inputs=ExperimentInputs(sources=["jd_docs"], artifacts_used=[]),
        representation=RepresentationSpec(type="feature_view", name="alignment_scores"),
        procedure=[],
        outputs=ExperimentOutputs(artifacts_created=["artifacts/features/alignment_scores.parquet"], notes=[], visualizations=[]),
        metrics={},
        evidence=EvidenceBundle(key_findings=[], source_examples=[]),
        recommended_decision="keep_core",
        status="completed",
    )
    register_manifest_artifacts(registry, manifest)
    assert len(registry.list()) == 1
