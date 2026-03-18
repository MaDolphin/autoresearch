from pydantic import BaseModel, Field


class SynthesisReport(BaseModel):
    report_id: str
    goal: str
    plan_id: str | None = None
    plan_summary: list[str] = Field(default_factory=list)
    executed_experiments: list[str] = Field(default_factory=list)
    experiment_summaries: dict[str, list[str]] = Field(default_factory=dict)
    validation_summaries: dict[str, list[str]] = Field(default_factory=dict)
    core_findings: list[str] = Field(default_factory=list)
    supporting_artifacts: list[str] = Field(default_factory=list)
    confidence_summary: dict[str, list[str]] = Field(default_factory=dict)
    open_questions: list[str] = Field(default_factory=list)
    recommended_next_steps: list[str] = Field(default_factory=list)
