from hr_autoresearch.protocols.validation import ValidationCheck, ValidationReport


def test_validation_report_round_trip():
    report = ValidationReport(
        target_id="exp-1",
        level="result",
        verdict="supported",
        checks=[
            ValidationCheck(name="counts_match", passed=True, details="ok"),
        ],
    )
    payload = report.model_dump()
    restored = ValidationReport.model_validate(payload)
    assert restored.verdict == "supported"
    assert restored.checks[0].name == "counts_match"
