from typer.testing import CliRunner

from hr_autoresearch.cli.main import app


def test_run_command_requires_goal_and_data(tmp_path):
    runner = CliRunner()
    result = runner.invoke(app, ["run", "--data", str(tmp_path), "--goal", "Analyze JD/PBC alignment"])
    assert result.exit_code == 0
    assert "report" in result.stdout.lower()
