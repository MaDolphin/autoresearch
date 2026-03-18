from pydantic import BaseModel, Field


class ValidationCheck(BaseModel):
    name: str
    passed: bool
    details: str | None = None


class ValidationReport(BaseModel):
    target_id: str
    level: str
    verdict: str
    checks: list[ValidationCheck] = Field(default_factory=list)
    confidence: str | None = None
    summary: str | None = None
