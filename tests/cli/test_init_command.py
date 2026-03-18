from typer.testing import CliRunner

from data_research.cli.main import app


runner = CliRunner()


def test_init_creates_workspace_under_auto_research_project(tmp_path):
    workspace = tmp_path / "auto-research-project" / "demo"
    result = runner.invoke(app, ["init", "--workspace", str(workspace)])

    assert result.exit_code == 0
    assert (workspace / ".hr-research").exists()
    assert (workspace / "artifacts").exists()
    assert "Data Research Framework" in result.stdout
