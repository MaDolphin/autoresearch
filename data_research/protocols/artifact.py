from typing import Any

from pydantic import BaseModel, Field


class ArtifactEntry(BaseModel):
    artifact_id: str
    name: str
    path: str
    type: str
    created_by_experiment: str
    created_by_agent: str
    derived_from_sources: list[str] = Field(default_factory=list)
    upstream_artifacts: list[str] = Field(default_factory=list)
    description: str
    intended_uses: list[str] = Field(default_factory=list)
    quality: dict[str, Any] = Field(default_factory=dict)
    status: str
    tags: list[str] = Field(default_factory=list)
