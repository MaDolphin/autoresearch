import tomllib
from pathlib import Path

from hr_autoresearch import __version__


ROOT = Path(__file__).resolve().parents[1]


def test_package_imports():
    assert isinstance(__version__, str)


def test_cli_entry_points_include_new_and_legacy_names():
    pyproject = tomllib.loads((ROOT / "pyproject.toml").read_text())
    scripts = pyproject["project"]["scripts"]
    assert "data-research" in scripts
    assert "hr-research" in scripts


def test_generic_cli_module_imports():
    from data_research.cli.main import app

    assert app is not None
