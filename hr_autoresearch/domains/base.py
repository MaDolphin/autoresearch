from __future__ import annotations

from typing import Protocol

from hr_autoresearch.profiling.scanner import ProfileSummary
from hr_autoresearch.protocols.plan import CandidatePath, DynamicAgentSpec


class DomainAdapter(Protocol):
    name: str

    def detect_sources(self, profile: ProfileSummary) -> dict[str, list[str]]: ...

    def propose_paths(self, goal: str, profile: ProfileSummary) -> list[CandidatePath]: ...

    def build_specialist_specs(self, paths: list[CandidatePath]) -> list[DynamicAgentSpec]: ...
