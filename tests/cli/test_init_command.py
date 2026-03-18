from typer.testing import CliRunner

from hr_autoresearch.cli.main import app


def test_init_creates_workspace(tmp_path):
    runner = CliRunner()
    result = runner.invoke(app, ["init", "--workspace", str(tmp_path)])
    assert result.exit_code == 0
    assert (tmp_path / ".hr-research").exists()
    assert (tmp_path / "artifacts").exists()
