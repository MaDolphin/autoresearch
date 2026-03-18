from hr_autoresearch.sdk.client import StubPlannerService
from hr_autoresearch.orchestration.planner import parse_plan_manifest


def test_stub_planner_service_returns_yaml_block():
    text = StubPlannerService().generate_plan_text(goal="Analyze alignment", context="ctx", cwd=".")
    assert "```yaml" in text


def test_stub_planner_service_includes_adapter_candidate_paths_in_plan():
    context = """Goal: Analyze alignment\n\nDomain Adapter: hr\nDetected Source Buckets:\n- jd_docs: 1 files\n- pbc_workbook: 1 files\n- meeting_notes: 1 files\nCandidate Paths:\n- jd_pbc_alignment: Matched role coverage and content overlap can be used to study JD/PBC alignment.\n- skill_overlap: Role content can be normalized into comparable capability overlap views.\n- org_network: Communication records can reveal collaboration structure and key actors.\n\nProfile Summary:\n- Root: /tmp/source-data\n- Total files: 3\n- Supported files: 3\n"""
    text = StubPlannerService().generate_plan_text(goal="Analyze alignment", context=context, cwd=".")
    plan = parse_plan_manifest(text)

    assert [path.theme for path in plan.candidate_paths] == [
        "jd_pbc_alignment",
        "skill_overlap",
        "org_network",
    ]
    assert plan.recommended_execution_order == [
        "jd_pbc_alignment",
        "skill_overlap",
        "org_network",
    ]
