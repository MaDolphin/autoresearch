from __future__ import annotations

from pathlib import Path

from hr_autoresearch.profiling.scanner import ProfileSummary


class PlanningClient:
    def generate_plan_text(self, goal: str, profile: ProfileSummary, cwd: str | Path) -> str:
        return f'''```yaml
plan_id: plan_stub
goal: {goal!r}
questions:
  - {goal!r}
data_sources: []
candidate_paths: []
recommended_execution_order: []
spawn_plan:
  fixed_agents:
    - research-planner
  dynamic_agents: []
```'''
