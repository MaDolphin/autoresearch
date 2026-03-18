from typer.testing import CliRunner

from hr_autoresearch.cli.main import app


def test_artifacts_list_command(tmp_path):
    runner = CliRunner()
    result = runner.invoke(app, ["artifacts", "list", "--workspace", str(tmp_path)])
    assert result.exit_code == 0
