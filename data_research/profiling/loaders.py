from __future__ import annotations

from pathlib import Path


def sample_text(path: str | Path, max_chars: int = 500) -> str:
    file_path = Path(path)
    try:
        return file_path.read_text(encoding="utf-8")[:max_chars]
    except Exception:
        return ""
