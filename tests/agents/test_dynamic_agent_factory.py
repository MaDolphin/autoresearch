from hr_autoresearch.sdk.agent_factory import build_dynamic_agent


def test_build_dynamic_alignment_agent():
    agent = build_dynamic_agent(
        name="jd-pbc-skill-alignment-agent",
        theme="jd_pbc_alignment",
        objective="Analyze JD/PBC alignment",
        inputs=["jd_docs", "pbc_docs"],
        preferred_representation="feature_view",
    )
    assert "alignment" in agent.description.lower()
