from __future__ import annotations

from datetime import datetime


def make_id(prefix: str) -> str:
    return f"{prefix}_{datetime.utcnow().strftime('%Y%m%d%H%M%S')}"
