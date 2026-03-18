from hr_autoresearch.domains.hr.adapter import HRDomainAdapter
from hr_autoresearch.orchestration.planner_context import build_planner_context
from hr_autoresearch.profiling.scanner import ProfileSummary


def test_planner_context_mentions_domain_when_adapter_present(tmp_path):
    adapter = HRDomainAdapter()
    profile = ProfileSummary(root="source-data", total_files=2, supported_files=2, file_types=["docx", "xlsx"], files=[])
    context = build_planner_context(tmp_path, "Analyze alignment", profile, adapter=adapter)
    assert "hr" in context.lower()
