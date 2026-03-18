from __future__ import annotations

from pathlib import Path

from hr_autoresearch.protocols.artifact import ArtifactEntry
from hr_autoresearch.utils.yaml_io import read_yaml, write_yaml


class ArtifactRegistry:
    def __init__(self, path: str | Path):
        self.path = Path(path)
        raw = read_yaml(self.path) or []
        self._entries = {entry["artifact_id"]: ArtifactEntry(**entry) for entry in raw}

    def add(self, entry: ArtifactEntry) -> None:
        self._entries[entry.artifact_id] = entry
        self._persist()

    def get(self, artifact_id: str) -> ArtifactEntry:
        return self._entries[artifact_id]

    def list(self) -> list[ArtifactEntry]:
        return list(self._entries.values())

    def _persist(self) -> None:
        payload = [entry.model_dump() for entry in self.list()]
        write_yaml(self.path, payload)
