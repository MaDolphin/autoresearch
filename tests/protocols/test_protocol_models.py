from hr_autoresearch.protocols.plan import ResearchPlan


def test_research_plan_round_trip():
    plan = ResearchPlan(
        plan_id="plan_1",
        goal="Analyze JD/PBC alignment",
        questions=["Are JD and PBC aligned?"],
        data_sources=[],
        candidate_paths=[],
        recommended_execution_order=[],
        spawn_plan={"fixed_agents": [], "dynamic_agents": []},
    )
    payload = plan.model_dump()
    assert payload["plan_id"] == "plan_1"
