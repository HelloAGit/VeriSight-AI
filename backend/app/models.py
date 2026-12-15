from enum import Enum
from typing import List
from pydantic import BaseModel, Field


class Framework(str, Enum):
    GDPR = "GDPR"
    EU_AI_ACT = "EU_AI_ACT"
    ISO_27001 = "ISO_27001"


class ControlStatus(str, Enum):
    COMPLIANT = "COMPLIANT"
    PARTIAL = "PARTIAL"
    NON_COMPLIANT = "NON_COMPLIANT"


class RiskSeverity(str, Enum):
    LOW = "LOW"
    MEDIUM = "MEDIUM"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


class TelemetrySnapshot(BaseModel):
    encryption_at_rest: bool = True
    encryption_in_transit: bool = True
    mfa_enforced: bool = False
    audit_logging_enabled: bool = True
    data_retention_days: int = 365
    human_oversight_enabled: bool = False
    ai_model_risk_tier: str = Field(
        default="limited",
        description="EU AI Act classification: minimal, limited, high, unacceptable",
    )
    incident_response_tested_days_ago: int = 180


class AssessmentRequest(BaseModel):
    organization_name: str = Field(..., example="Acme FinTech SME")
    industry: str = Field(default="B2B SaaS", example="FinTech")
    frameworks: List[Framework] = Field(
        default=[Framework.GDPR, Framework.EU_AI_ACT, Framework.ISO_27001]
    )
    policy_document_text: str = Field(
        ...,
        description="Raw text from privacy policy, AI system card, or ISMS policy.",
    )
    telemetry: TelemetrySnapshot = Field(default_factory=TelemetrySnapshot)


class ControlEvaluation(BaseModel):
    control_id: str
    framework: Framework
    title: str
    article_reference: str
    status: ControlStatus
    weight: float
    finding: str
    remediation: str
    evidence_sources: List[str]


class RiskFactorAttribution(BaseModel):
    factor: str
    framework: Framework
    points_added: float
    rationale: str


class ExplainableRiskReport(BaseModel):
    overall_score: float = Field(..., ge=0, le=100, description="0 = zero risk, 100 = critical risk")
    compliance_readiness_pct: float = Field(..., ge=0, le=100)
    severity: RiskSeverity
    attributions: List[RiskFactorAttribution]
    executive_summary: str


class EvidenceArtifact(BaseModel):
    artifact_id: str
    control_id: str
    framework: Framework
    artifact_type: str
    collected_at: str
    sha256_digest: str
    summary: str


class AuditPackage(BaseModel):
    package_id: str
    generated_at: str
    organization_name: str
    frameworks_covered: List[Framework]
    total_controls_evaluated: int
    compliant_controls: int
    gaps_identified: int
    evidence_artifacts: List[EvidenceArtifact]
    auditor_attestation_note: str


class AgentTraceLog(BaseModel):
    agent_name: str
    step: str
    duration_ms: float
    output_summary: str


class AssessmentResponse(BaseModel):
    assessment_id: str
    timestamp: str
    organization_name: str
    control_evaluations: List[ControlEvaluation]
    risk_report: ExplainableRiskReport
    audit_package: AuditPackage
    agent_traces: List[AgentTraceLog]
