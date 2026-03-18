from hr_autoresearch.core.config import load_config, resolve_planner_mode


def test_cli_planner_mode_overrides_config(tmp_path):
    (tmp_path / "research.yaml").write_text("planner:\n  mode: stub\n")
    config = load_config(tmp_path)
    assert resolve_planner_mode(config, cli_mode="live") == "live"
