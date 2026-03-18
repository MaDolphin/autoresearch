import importlib


def test_primary_package_name_imports():
    pkg = importlib.import_module("data_research")
    assert pkg is not None
