from hr_autoresearch.domains.hr.adapter import HRDomainAdapter
from hr_autoresearch.profiling.scanner import ProfileSummary


def test_hr_adapter_proposes_alignment_path_when_jd_and_pbc_exist():
    adapter = HRDomainAdapter()
    profile = ProfileSummary(
        root="source-data",
        total_files=2,
        supported_files=2,
        file_types=["docx", "xlsx"],
        files=[
            "0122测试岗位说明书/52002342 HR数据专家.docx",
            "DHR考核指标明细-更新版.xlsx",
        ],
    )
    paths = adapter.propose_paths(goal="Analyze role alignment", profile=profile)
    assert any(path.theme == "jd_pbc_alignment" for path in paths)


def test_hr_adapter_proposes_demo_primary_and_secondary_paths():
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
    paths = adapter.propose_paths(goal="Analyze role alignment", profile=profile)
    assert [path.theme for path in paths[:3]] == [
        "jd_pbc_alignment",
        "skill_overlap",
        "org_network",
    ]
