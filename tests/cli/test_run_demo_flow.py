from typer.testing import CliRunner

from data_research.cli.main import app


runner = CliRunner()


def test_run_command_executes_demo_flow_under_auto_research_project(tmp_path):
    data_dir = tmp_path / "data"
    data_dir.mkdir()
    (data_dir / "0122测试岗位说明书.docx").write_text("jd sample", encoding="utf-8")
    (data_dir / "DHR考核指标明细-更新版.xlsx").write_text("pbc sample", encoding="utf-8")
    (data_dir / "meeting_notes.md").write_text("meeting sample", encoding="utf-8")

    workspace = tmp_path / "auto-research-project" / "demo"
    result = runner.invoke(
        app,
        [
            "run",
            "--workspace",
            str(workspace),
            "--data",
            str(data_dir),
            "--goal",
            "Analyze alignment",
            "--domain",
            "hr",
        ],
    )

    assert result.exit_code == 0
    assert list((workspace / "plans").glob("*.yaml"))
    assert list((workspace / "experiments").glob("*.yaml"))
    assert list((workspace / "validations").glob("*.yaml"))
    assert list((workspace / "reports").glob("*.md"))
