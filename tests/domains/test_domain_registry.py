from hr_autoresearch.domains.registry import DomainRegistry


def test_domain_registry_can_register_adapter():
    registry = DomainRegistry()
    registry.register("hr", object())
    assert registry.get("hr") is not None
