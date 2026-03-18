from hr_autoresearch.core.paths import WorkspacePaths
from hr_autoresearch.domains.hr.adapter import HRDomainAdapter
from hr_autoresearch.orchestration.demo_executor import execute_demo_paths
from hr_autoresearch.orchestration.runner import save_experiment_manifest, save_validation_report
from hr_autoresearch.orchestration.validator import validate_demo_results
from hr_autoresearch.profiling.scanner import scan_data_dir


def test_demo_run_persists_experiments_and_validations(tmp_path):
    (tmp_path / "data").mkdir()
    (tmp_path / "data" / "0122测试岗位说明书.docx").write_text("jd sample", encoding="utf-8")
    (tmp_path / "data" / "DHR考核指标明细-更新版.xlsx").write_text("pbc sample", encoding="utf-8")
    (tmp_path / "data" / "meeting_notes.md").write_text("meeting sample", encoding="utf-8")

    workspace = tmp_path / "workspace"
    paths = WorkspacePaths.from_root(workspace)
    paths.create()

    profile = scan_data_dir(tmp_path / "data")
    results = execute_demo_paths(goal="Analyze alignment", profile=profile, adapter=HRDomainAdapter())
    validations = validate_demo_results(results)

    for result in results:
        save_experiment_manifest(result, paths.experiments_dir)
    for validation in validations:
        save_validation_report(validation, paths.validations_dir)

    assert any(paths.experiments_dir.iterdir())
    assert any(paths.validations_dir.iterdir())
