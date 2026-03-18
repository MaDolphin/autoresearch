from __future__ import annotations

from typing import Any

from hr_autoresearch.domains.hr.adapter import HRDomainAdapter


class DomainRegistry:
    def __init__(self) -> None:
        self._registry: dict[str, Any] = {}

    def register(self, name: str, adapter: Any) -> None:
        self._registry[name] = adapter

    def get(self, name: str) -> Any:
        return self._registry.get(name)

    def list(self) -> list[str]:
        return sorted(self._registry)


def build_default_registry() -> DomainRegistry:
    registry = DomainRegistry()
    registry.register("hr", HRDomainAdapter())
    return registry
