from __future__ import annotations

from pathlib import Path

from pydantic import BaseModel, Field

SUPPORTED_EXTENSIONS = {".xlsx", ".csv", ".md", ".docx", ".txt"}


class ProfileSummary(BaseModel):
    root: str
    total_files: int = 0
    supported_files: int = 0
    file_types: list[str] = Field(default_factory=list)
    files: list[str] = Field(default_factory=list)


def scan_data_dir(data_dir: str | Path) -> ProfileSummary:
    root = Path(data_dir)
    matched_files: list[Path] = []
    suffixes: set[str] = set()

    for path in sorted(root.rglob("*")):
        if not path.is_file():
            continue
        suffix = path.suffix.lower()
        if suffix in SUPPORTED_EXTENSIONS:
            matched_files.append(path)
            suffixes.add(suffix.lstrip('.'))

    return ProfileSummary(
        root=str(root),
        total_files=sum(1 for path in root.rglob("*") if path.is_file()),
        supported_files=len(matched_files),
        file_types=sorted(suffixes),
        files=[str(path.relative_to(root)) for path in matched_files],
    )
