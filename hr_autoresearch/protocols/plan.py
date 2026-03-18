from typing import Any

from pydantic import BaseModel, Field


class DataSourceRef(BaseModel):
    source_id: str
    type: str
    path: str
    status: str = "available"


class CandidatePath(BaseModel):
    path_id: str
    theme: str
    representation: str
    hypothesis: str
    estimated_value: str | None = None
    estimated_cost: str | None = None


class DynamicAgentSpec(BaseModel):
    name: str
    theme: str
    objective: str
    inputs: list[str] = Field(default_factory=list)
    preferred_representation: str | None = None
    required_outputs: list[str] = Field(default_factory=list)


class SpawnPlan(BaseModel):
    fixed_agents: list[str] = Field(default_factory=list)
    dynamic_agents: list[str] | list[DynamicAgentSpec] = Field(default_factory=list)


class ResearchPlan(BaseModel):
    plan_id: str
    goal: str
    questions: list[str]
    data_sources: list[DataSourceRef]
    candidate_paths: list[CandidatePath]
    recommended_execution_order: list[str]
    spawn_plan: SpawnPlan | dict[str, Any]
    risks: list[str] = Field(default_factory=list)
    success_criteria: list[str] = Field(default_factory=list)
