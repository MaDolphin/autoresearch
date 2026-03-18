from hr_autoresearch.orchestration.planner import extract_planner_summary, parse_plan_manifest


def test_extract_planner_summary_reads_text_before_yaml():
    text = "Summary line\n\n```yaml\nplan_id: p1\ngoal: g\nquestions: []\ndata_sources: []\ncandidate_paths: []\nrecommended_execution_order: []\nspawn_plan:\n  fixed_agents: []\n  dynamic_agents: []\n```"
    assert extract_planner_summary(text) == "Summary line"
