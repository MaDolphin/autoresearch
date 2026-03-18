from __future__ import annotations

from dataclasses import dataclass


@dataclass
class RepresentationArtifact:
    path: str
    type: str
    description: str = ""
