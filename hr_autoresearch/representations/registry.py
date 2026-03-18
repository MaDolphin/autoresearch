from __future__ import annotations

from hr_autoresearch.representations.builder import RepresentationArtifact


class RepresentationRegistry:
    def __init__(self) -> None:
        self._items: list[RepresentationArtifact] = []

    def add(self, artifact: RepresentationArtifact) -> None:
        self._items.append(artifact)

    def list(self) -> list[RepresentationArtifact]:
        return list(self._items)
