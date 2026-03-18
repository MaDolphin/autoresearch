from hr_autoresearch.domains.matching import CoverageRecord


def test_coverage_record_supports_missing_right_source():
    record = CoverageRecord(key="52002342", status="missing_right_source")
    assert record.status == "missing_right_source"
