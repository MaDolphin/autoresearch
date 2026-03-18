from hr_autoresearch.sdk.client import StubPlannerService


def test_stub_planner_service_returns_yaml_block():
    text = StubPlannerService().generate_plan_text(goal="Analyze alignment", context="ctx", cwd=".")
    assert "```yaml" in text
