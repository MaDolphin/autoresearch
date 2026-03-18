from hr_autoresearch.orchestration.planner import should_fallback_to_stub


def test_should_fallback_to_stub_when_user_accepts(monkeypatch):
    monkeypatch.setattr("builtins.input", lambda _: "y")
    assert should_fallback_to_stub("ask") is True
