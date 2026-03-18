from pathlib import Path

from hr_autoresearch.domains.hr.adapter import HRDomainAdapter
from hr_autoresearch.orchestration.demo_executor import execute_demo_paths
from hr_autoresearch.profiling.scanner import scan_data_dir


def test_demo_executor_returns_primary_and_secondary_results(tmp_path):
    (tmp_path / "0122测试岗位说明书.docx").write_text("jd sample", encoding="utf-8")
    (tmp_path / "DHR考核指标明细-更新版.xlsx").write_text("pbc sample", encoding="utf-8")
    (tmp_path / "meeting_notes.md").write_text("meeting sample", encoding="utf-8")

    profile = scan_data_dir(tmp_path)
    adapter = HRDomainAdapter()

    results = execute_demo_paths(goal="Analyze alignment", profile=profile, adapter=adapter)

    themes = {result.theme for result in results}
    assert "jd_pbc_alignment" in themes
    assert "skill_overlap" in themes
    assert "org_network" in themes
