from pydantic import BaseModel, Field


class SynthesisReport(BaseModel):
    report_id: str
    goal: str
    executed_experiments: list[str] = Field(default_factory=list)
    core_findings: list[str] = Field(default_factory=list)
    supporting_artifacts: list[str] = Field(default_factory=list)
    confidence_summary: dict[str, list[str]] = Field(default_factory=dict)
    open_questions: list[str] = Field(default_factory=list)
    recommended_next_steps: list[str] = Field(default_factory=list)
