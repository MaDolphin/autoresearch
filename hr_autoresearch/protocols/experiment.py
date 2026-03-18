from typing import Any

from pydantic import BaseModel, Field


class ExperimentInputs(BaseModel):
    sources: list[str] = Field(default_factory=list)
    artifacts_used: list[str] = Field(default_factory=list)


class RepresentationSpec(BaseModel):
    type: str
    name: str
    rationale: str | None = None


class ExperimentOutputs(BaseModel):
    artifacts_created: list[str] = Field(default_factory=list)
    notes: list[str] = Field(default_factory=list)
    visualizations: list[str] = Field(default_factory=list)


class SourceExample(BaseModel):
    source_ref: str
    note: str


class EvidenceBundle(BaseModel):
    key_findings: list[str] = Field(default_factory=list)
    source_examples: list[SourceExample] = Field(default_factory=list)


class ExperimentManifest(BaseModel):
    experiment_id: str
    plan_id: str
    agent_id: str
    theme: str
    question: str
    hypothesis: str
    inputs: ExperimentInputs
    representation: RepresentationSpec
    procedure: list[str] = Field(default_factory=list)
    outputs: ExperimentOutputs
    metrics: dict[str, Any] = Field(default_factory=dict)
    evidence: EvidenceBundle
    limitations: list[str] = Field(default_factory=list)
    recommended_decision: str
    status: str
    confidence: str | None = None
