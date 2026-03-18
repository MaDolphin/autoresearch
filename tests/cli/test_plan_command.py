from typer.testing import CliRunner

from hr_autoresearch.cli.main import app


def test_plan_command_writes_plan(tmp_path):
    (tmp_path / "data").mkdir()
    (tmp_path / "data" / "jd.md").write_text("# JD")

    runner = CliRunner()
    runner.invoke(app, ["init", "--workspace", str(tmp_path)])
    result = runner.invoke(
        app,
        [
            "plan",
            "--workspace",
            str(tmp_path),
            "--data",
            str(tmp_path / "data"),
            "--goal",
            "Analyze JD/PBC alignment",
        ],
    )

    assert result.exit_code == 0
    assert any((tmp_path / "plans").glob("plan_*.yaml"))
