from hr_autoresearch.reports.writer import write_report_markdown
from hr_autoresearch.protocols.report import SynthesisReport


def test_write_report_markdown(tmp_path):
    report = SynthesisReport(
        report_id="report_1",
        goal="Analyze alignment",
        executed_experiments=["exp_1"],
        core_findings=["Finding 1"],
        supporting_artifacts=[],
        confidence_summary={},
        open_questions=[],
        recommended_next_steps=[],
    )
    path = write_report_markdown(tmp_path, report)
    assert path.exists()
    assert "Finding 1" in path.read_text()
