from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path


@dataclass
class WorkspacePaths:
    root: Path
    state_dir: Path
    plans_dir: Path
    experiments_dir: Path
    validations_dir: Path
    artifacts_dir: Path
    reports_dir: Path

    @classmethod
    def from_root(cls, workspace: str | Path) -> "WorkspacePaths":
        root = Path(workspace)
        return cls(
            root=root,
            state_dir=root / ".hr-research",
            plans_dir=root / "plans",
            experiments_dir=root / "experiments",
            validations_dir=root / "validations",
            artifacts_dir=root / "artifacts",
            reports_dir=root / "reports",
        )

    def create(self) -> None:
        for path in [
            self.root,
            self.state_dir,
            self.plans_dir,
            self.experiments_dir,
            self.validations_dir,
            self.artifacts_dir,
            self.reports_dir,
        ]:
            path.mkdir(parents=True, exist_ok=True)
