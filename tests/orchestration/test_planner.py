from hr_autoresearch.orchestration.planner import parse_plan_manifest


def test_parse_plan_manifest_extracts_yaml_block():
    text = """PLAN\n```yaml\nplan_id: plan_1\ngoal: test\nquestions: []\ndata_sources: []\ncandidate_paths: []\nrecommended_execution_order: []\nspawn_plan:\n  fixed_agents: []\n  dynamic_agents: []\n```"""
    plan = parse_plan_manifest(text)
    assert plan.plan_id == "plan_1"
