from typer.testing import CliRunner

from hr_autoresearch.cli.main import app


def test_profile_command_writes_summary(tmp_path):
    (tmp_path / "data").mkdir()
    (tmp_path / "data" / "roles.xlsx").write_text("placeholder")

    runner = CliRunner()
    runner.invoke(app, ["init", "--workspace", str(tmp_path)])
    result = runner.invoke(app, ["profile", "--workspace", str(tmp_path), "--data", str(tmp_path / "data")])

    assert result.exit_code == 0
    assert (tmp_path / ".hr-research" / "profile.yaml").exists()
