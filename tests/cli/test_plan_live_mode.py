from typer.testing import CliRunner
from hr_autoresearch.cli.main import app


def test_plan_command_accepts_planner_mode_override(tmp_path):
    (tmp_path / "data").mkdir()
    (tmp_path / "data" / "jd.md").write_text("# JD")
    runner = CliRunner()
    runner.invoke(app, ["init", "--workspace", str(tmp_path)])
    result = runner.invoke(
        app,
        [
            "plan",
            "--workspace", str(tmp_path),
            "--data", str(tmp_path / "data"),
            "--goal", "Analyze JD/PBC alignment",
            "--planner-mode", "stub",
        ],
    )
    assert result.exit_code == 0
