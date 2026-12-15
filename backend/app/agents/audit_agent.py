import hashlib
import uuid
from datetime import datetime, timezone
from typing import List
from app.models import (
    AuditPackage,
    ControlEvaluation,
    ControlStatus,
    EvidenceArtifact,
    Framework,
)


class AuditEvidenceAgent:
    """Compiles cryptographic-hashed evidence artifacts into an auditor-ready compliance package."""

    name = "AuditEvidenceAgent"

    def compile_package(
        self,
        organization_name: str,
        frameworks: List[Framework],
        evaluations: List[ControlEvaluation],
    ) -> AuditPackage:
        now = datetime.now(timezone.utc).isoformat()
        artifacts: List[EvidenceArtifact] = []

        for ev in evaluations:
            payload = f"{organization_name}|{ev.control_id}|{ev.status.value}|{ev.finding}|{now}"
            digest = hashlib.sha256(payload.encode("utf-8")).hexdigest()
            artifacts.append(
                EvidenceArtifact(
                    artifact_id=f"EVD-{uuid.uuid4().hex[:8].upper()}",
                    control_id=ev.control_id,
                    framework=ev.framework,
                    artifact_type="AutomatedControlAttestation",
                    collected_at=now,
                    sha256_digest=digest,
                    summary=f"[{ev.status.value}] {ev.title}: {ev.finding}",
                )
            )

        compliant_count = sum(1 for e in evaluations if e.status == ControlStatus.COMPLIANT)
        gaps_count = len(evaluations) - compliant_count

        return AuditPackage(
            package_id=f"AUD-{uuid.uuid4().hex[:10].upper()}",
            generated_at=now,
            organization_name=organization_name,
            frameworks_covered=frameworks,
            total_controls_evaluated=len(evaluations),
            compliant_controls=compliant_count,
            gaps_identified=gaps_count,
            evidence_artifacts=artifacts,
            auditor_attestation_note=(
                "Evidence package automatically compiled and SHA-256 fingerprinted by VeriSight AI "
                "Multi-Agent Audit Engine for external auditor verification."
            ),
        )
