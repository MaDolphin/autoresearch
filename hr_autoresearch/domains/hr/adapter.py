from __future__ import annotations

from hr_autoresearch.profiling.scanner import ProfileSummary
from hr_autoresearch.protocols.plan import CandidatePath, DynamicAgentSpec


class HRDomainAdapter:
    name = "hr"

    def detect_sources(self, profile: ProfileSummary) -> dict[str, list[str]]:
        buckets: dict[str, list[str]] = {}
        for file in profile.files:
            lower = file.lower()
            if "岗位说明书" in file or lower.endswith('.docx'):
                buckets.setdefault("jd_docs", []).append(file)
            if "考核指标" in file or lower.endswith('.xlsx'):
                buckets.setdefault("pbc_workbook", []).append(file)
        return buckets

    def propose_paths(self, goal: str, profile: ProfileSummary) -> list[CandidatePath]:
        return []

    def build_specialist_specs(self, paths: list[CandidatePath]) -> list[DynamicAgentSpec]:
        return []
