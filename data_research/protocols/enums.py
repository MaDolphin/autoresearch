from enum import Enum


class ArtifactType(str, Enum):
    DOCUMENT_VIEW = "document_view"
    NORMALIZED_VIEW = "normalized_view"
    ENTITY_VIEW = "entity_view"
    RELATION_VIEW = "relation_view"
    FEATURE_VIEW = "feature_view"
    NETWORK_VIEW = "network_view"
    REPORT_VIEW = "report_view"
    VISUALIZATION = "visualization"


class DecisionStatus(str, Enum):
    KEEP_CORE = "keep_core"
    KEEP_OPTIONAL = "keep_optional"
    MERGE = "merge"
    REVIEW = "review"
    DISCARD = "discard"


class ExperimentStatus(str, Enum):
    PENDING = "pending"
    COMPLETED = "completed"
    FAILED = "failed"


class QuestionTheme(str, Enum):
    JD_PBC_ALIGNMENT = "jd_pbc_alignment"
    SKILL_OVERLAP = "skill_overlap"
    AI_OPPORTUNITY = "ai_opportunity"
    ORG_NETWORK = "org_network"
    GENERAL = "general"


class CoverageStatus(str, Enum):
    MATCHED = "matched"
    MISSING_LEFT_SOURCE = "missing_left_source"
    MISSING_RIGHT_SOURCE = "missing_right_source"
    PARTIAL = "partial"
    UNMATCHABLE = "unmatchable"
