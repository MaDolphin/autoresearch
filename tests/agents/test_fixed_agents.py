from hr_autoresearch.agents.fixed_agents import build_fixed_agents


def test_build_fixed_agents_includes_planner():
    agents = build_fixed_agents()
    assert "research-planner" in agents
