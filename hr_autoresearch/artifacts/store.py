from __future__ import annotations

from pathlib import Path

from hr_autoresearch.utils.yaml_io import write_yaml


class FilesystemStore:
    def __init__(self, root: str | Path):
        self.root = Path(root)
        self.root.mkdir(parents=True, exist_ok=True)

    def write_yaml(self, relative_path: str, payload: dict) -> Path:
        return write_yaml(self.root / relative_path, payload)
