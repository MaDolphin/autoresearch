from hr_autoresearch.domains.hr.adapter import HRDomainAdapter
from hr_autoresearch.orchestration.planner_context import build_planner_context
from hr_autoresearch.profiling.scanner import ProfileSummary


def test_planner_context_mentions_domain_when_adapter_present(tmp_path):
    adapter = HRDomainAdapter()
    profile = ProfileSummary(root="source-data", total_files=2, supported_files=2, file_types=["docx", "xlsx"], files=[])
    context = build_planner_context(tmp_path, "Analyze alignment", profile, adapter=adapter)
    assert "hr" in context.lower()


def test_planner_context_mentions_demo_path_themes_when_adapter_present(tmp_path):
    adapter = HRDomainAdapter()
    profile = ProfileSummary(
        root="source-data",
        total_files=3,
        supported_files=3,
        file_types=["docx", "md", "xlsx"],
        files=[
            "0122测试岗位说明书/52002342 HR数据专家.docx",
            "DHR考核指标明细-更新版.xlsx",
            "meeting_notes.md",
        ],
    )
    context = build_planner_context(tmp_path, "Analyze alignment", profile, adapter=adapter)
    assert "jd_pbc_alignment" in context
    assert "skill_overlap" in context
    assert "org_network" in context
