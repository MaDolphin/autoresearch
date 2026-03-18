from hr_autoresearch.profiling.scanner import scan_data_dir


def test_scan_data_dir_groups_supported_files(tmp_path):
    (tmp_path / "roles.xlsx").write_text("placeholder")
    (tmp_path / "jd.md").write_text("# JD")
    result = scan_data_dir(tmp_path)
    assert "xlsx" in result.file_types
    assert "md" in result.file_types
