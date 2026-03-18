import importlib


def test_new_package_name_imports():
    pkg = importlib.import_module("data_research")
    assert pkg is not None


def test_legacy_package_name_still_imports():
    pkg = importlib.import_module("hr_autoresearch")
    assert pkg is not None
