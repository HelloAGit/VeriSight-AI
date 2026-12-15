import time
import uuid
from datetime import datetime, timezone
from app.agents.audit_agent import AuditEvidenceAgent
from app.agents.document_agent import DocumentAnalysisAgent
from app.agents.monitoring_agent import ContinuousMonitoringAgent
from app.agents.risk_agent import ExplainableRiskAgent
from app.models import AgentTraceLog, AssessmentRequest, AssessmentResponse


class ComplianceOrchestrator:
    """Coordinates autonomous compliance agents sequentially with full execution telemetry."""

    def __init__(self) -> None:
        self.doc_agent = DocumentAnalysisAgent()
        self.monitoring_agent = ContinuousMonitoringAgent()
        self.risk_agent = ExplainableRiskAgent()
        self.audit_agent = AuditEvidenceAgent()

    def run_assessment(self, request: AssessmentRequest) -> AssessmentResponse:
        traces: list[AgentTraceLog] = []

        t0 = time.perf_counter()
        doc_findings = self.doc_agent.analyze(request.policy_document_text, request.frameworks)
        traces.append(
            AgentTraceLog(
                agent_name=self.doc_agent.name,
                step="Policy & Regulatory Clause Extraction",
                duration_ms=round((time.perf_counter() - t0) * 1000, 2),
                output_summary=f"Analyzed policy text across {len(doc_findings)} regulatory controls.",
            )
        )

        t1 = time.perf_counter()
        evaluations = self.monitoring_agent.evaluate_controls(
            request.frameworks, doc_findings, request.telemetry
        )
        traces.append(
            AgentTraceLog(
                agent_name=self.monitoring_agent.name,
                step="Telemetry Drift & Control Verification",
                duration_ms=round((time.perf_counter() - t1) * 1000, 2),
                output_summary=f"Evaluated {len(evaluations)} controls against live system telemetry.",
            )
        )

        t2 = time.perf_counter()
        risk_report = self.risk_agent.score(evaluations, request.organization_name)
        traces.append(
            AgentTraceLog(
                agent_name=self.risk_agent.name,
                step="Explainable Risk Attribution",
                duration_ms=round((time.perf_counter() - t2) * 1000, 2),
                output_summary=f"Computed risk score {risk_report.overall_score}/100 ({risk_report.severity.value}).",
            )
        )

        t3 = time.perf_counter()
        audit_package = self.audit_agent.compile_package(
            request.organization_name, request.frameworks, evaluations
        )
        traces.append(
            AgentTraceLog(
                agent_name=self.audit_agent.name,
                step="Cryptographic Evidence Packaging",
                duration_ms=round((time.perf_counter() - t3) * 1000, 2),
                output_summary=f"Generated audit bundle {audit_package.package_id} with {len(audit_package.evidence_artifacts)} hashed artifacts.",
            )
        )

        return AssessmentResponse(
            assessment_id=f"ASM-{uuid.uuid4().hex[:10].upper()}",
            timestamp=datetime.now(timezone.utc).isoformat(),
            organization_name=request.organization_name,
            control_evaluations=evaluations,
            risk_report=risk_report,
            audit_package=audit_package,
            agent_traces=traces,
        )
