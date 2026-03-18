from hr_autoresearch import __version__


def test_package_imports():
    assert isinstance(__version__, str)
