from hr_autoresearch.orchestration.runner import parse_experiment_manifest


def test_parse_experiment_manifest_extracts_yaml_block():
    text = """RESULT\n```yaml\nexperiment_id: exp_1\nplan_id: plan_1\nagent_id: a1\ntheme: jd_pbc_alignment\nquestion: q\nhypothesis: h\ninputs:\n  sources: []\n  artifacts_used: []\nrepresentation:\n  type: feature_view\n  name: test\nprocedure: []\noutputs:\n  artifacts_created: []\n  notes: []\n  visualizations: []\nmetrics: {}\nevidence:\n  key_findings: []\n  source_examples: []\nrecommended_decision: keep_optional\nstatus: completed\n```"""
    manifest = parse_experiment_manifest(text)
    assert manifest.experiment_id == "exp_1"
