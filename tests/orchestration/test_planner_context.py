from hr_autoresearch.orchestration.planner_context import build_planner_context
from hr_autoresearch.profiling.scanner import ProfileSummary


def test_build_planner_context_includes_profile_and_goal(tmp_path):
    profile = ProfileSummary(root="/data", total_files=2, supported_files=2, file_types=["md"], files=["jd.md"])
    context = build_planner_context(
        workspace=tmp_path,
        goal="Analyze JD/PBC alignment",
        profile=profile,
    )
    assert "Analyze JD/PBC alignment" in context
    assert "jd.md" in context
