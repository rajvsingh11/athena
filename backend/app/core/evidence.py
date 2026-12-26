from enum import Enum


class DocumentStatus(str, Enum):
    PENDING_REVIEW = "pending_review"
    APPROVED = "approved"
    REJECTED = "rejected"
    SUPERSEDED = "superseded"
    REVOKED = "revoked"


class DocumentType(str, Enum):
    CLINICAL_GUIDELINE = "clinical_guideline"
    SYSTEMATIC_REVIEW = "systematic_review"
    META_ANALYSIS = "meta_analysis"
    RANDOMIZED_TRIAL = "randomized_trial"
    OBSERVATIONAL_STUDY = "observational_study"
    PUBLIC_HEALTH_RESOURCE = "public_health_resource"
    OTHER = "other"


class EvidenceClassification(str, Enum):
    GUIDELINE = "guideline"
    SYSTEMATIC_REVIEW = "systematic_review"
    META_ANALYSIS = "meta_analysis"
    CLINICAL_TRIAL = "clinical_trial"
    OBSERVATIONAL = "observational"
    EXPERT_RESOURCE = "expert_resource"
    OTHER = "other"


class ReviewDecision(str, Enum):
    APPROVE = "approve"
    REJECT = "reject"
    REQUEST_REVISION = "request_revision"