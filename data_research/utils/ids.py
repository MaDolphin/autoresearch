from __future__ import annotations

from datetime import UTC, datetime


def make_id(prefix: str) -> str:
    return f"{prefix}_{datetime.now(UTC).strftime('%Y%m%d%H%M%S%f')}"
