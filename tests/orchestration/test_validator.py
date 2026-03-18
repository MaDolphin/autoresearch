from hr_autoresearch.domains.hr.adapter import HRDomainAdapter
from hr_autoresearch.orchestration.demo_executor import execute_demo_paths
from hr_autoresearch.orchestration.validator import validate_demo_results
from hr_autoresearch.profiling.scanner import scan_data_dir


def test_validate_demo_results_returns_supported_or_partial_verdicts(tmp_path):
    (tmp_path / "0122测试岗位说明书.docx").write_text("jd sample", encoding="utf-8")
    (tmp_path / "DHR考核指标明细-更新版.xlsx").write_text("pbc sample", encoding="utf-8")
    (tmp_path / "meeting_notes.md").write_text("meeting sample", encoding="utf-8")

    profile = scan_data_dir(tmp_path)
    results = execute_demo_paths(goal="Analyze alignment", profile=profile, adapter=HRDomainAdapter())
    reports = validate_demo_results(results)

    assert reports
    assert all(report.verdict for report in reports)
    assert {report.verdict for report in reports} <= {"supported", "partial"}
