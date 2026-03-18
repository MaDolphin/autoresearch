from __future__ import annotations

from pydantic import BaseModel, Field


class CoverageRecord(BaseModel):
    key: str
    status: str
    left_refs: list[str] = Field(default_factory=list)
    right_refs: list[str] = Field(default_factory=list)
