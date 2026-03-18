from hr_autoresearch.artifacts.registry import ArtifactRegistry
from hr_autoresearch.protocols.artifact import ArtifactEntry


def test_registry_persists_entries(tmp_path):
    registry = ArtifactRegistry(tmp_path / "artifacts.yaml")
    entry = ArtifactEntry(
        artifact_id="art_1",
        name="alignment_scores",
        path="artifacts/features/alignment.parquet",
        type="feature_view",
        created_by_experiment="exp_1",
        created_by_agent="alignment-agent",
        description="Alignment scores",
        status="keep_core",
    )
    registry.add(entry)
    reloaded = ArtifactRegistry(tmp_path / "artifacts.yaml")
    assert reloaded.get("art_1").name == "alignment_scores"
