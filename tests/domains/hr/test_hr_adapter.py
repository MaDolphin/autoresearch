from hr_autoresearch.domains.hr.adapter import HRDomainAdapter
from hr_autoresearch.profiling.scanner import ProfileSummary


def test_hr_adapter_detects_jd_and_pbc_sources():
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
    sources = adapter.detect_sources(profile)
    assert "jd_docs" in sources
    assert "pbc_workbook" in sources
