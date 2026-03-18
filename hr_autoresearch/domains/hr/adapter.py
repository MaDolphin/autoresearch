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
            if "email" in lower or "邮件" in file:
                buckets.setdefault("email_logs", []).append(file)
            if "meeting" in lower or "会议" in file:
                buckets.setdefault("meeting_notes", []).append(file)
        return buckets

    def propose_paths(self, goal: str, profile: ProfileSummary) -> list[CandidatePath]:
        sources = self.detect_sources(profile)
        paths: list[CandidatePath] = []

        if sources.get("jd_docs") and sources.get("pbc_workbook"):
            paths.append(
                CandidatePath(
                    path_id="path_hr_alignment",
                    theme="jd_pbc_alignment",
                    representation="feature_view",
                    hypothesis="Matched role coverage and content overlap can be used to study JD/PBC alignment.",
                    estimated_value="high",
                    estimated_cost="medium",
                )
            )
            paths.append(
                CandidatePath(
                    path_id="path_hr_overlap",
                    theme="skill_overlap",
                    representation="feature_view",
                    hypothesis="Role content can be normalized into comparable capability overlap views.",
                    estimated_value="medium",
                    estimated_cost="medium",
                )
            )

        if sources.get("email_logs") or sources.get("meeting_notes"):
            paths.append(
                CandidatePath(
                    path_id="path_hr_network",
                    theme="org_network",
                    representation="network_view",
                    hypothesis="Communication records can reveal collaboration structure and key actors.",
                    estimated_value="medium",
                    estimated_cost="medium",
                )
            )

        return paths

    def build_specialist_specs(self, paths: list[CandidatePath]) -> list[DynamicAgentSpec]:
        return []
