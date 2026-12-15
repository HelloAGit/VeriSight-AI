# GitHub Copilot Engineering Instructions — VeriSight AI

## Project Context
VeriSight AI is a cloud-native, multi-agent AI platform automating regulatory compliance, enterprise risk assessment, and audit preparation for SMEs across **GDPR**, the **EU AI Act**, and **ISO/IEC 27001**.

## Architecture & Agent Topology
- `backend/app/orchestrator.py`: Coordinates 4 autonomous agents sequentially with per-step latency telemetry (`AgentTraceLog`):
  1. `DocumentAnalysisAgent` (`backend/app/agents/document_agent.py`): Extracts regulatory obligations and maps policy clauses to control IDs.
  2. `ContinuousMonitoringAgent` (`backend/app/agents/monitoring_agent.py`): Detects infrastructure and policy drift against live cloud telemetry snapshots.
  3. `ExplainableRiskAgent` (`backend/app/agents/risk_agent.py`): Computes normalized $0-100$ risk scores with deterministic factor attributions (`RiskFactorAttribution`).
  4. `AuditEvidenceAgent` (`backend/app/agents/audit_agent.py`): Compiles SHA-256 fingerprinted evidence bundles (`AuditPackage`).

## Coding & Deployment Standards
- **Python**: 3.11+, strict type hints, Pydantic v2 models (`backend/app/models.py`), FastAPI async/sync endpoints (`backend/app/main.py`).
- **No Shell Scripts Required for Setup**: Rely on `.devcontainer/devcontainer.json` for zero-config Codespaces / VS Code Dev Container initialization and `.github/workflows/deploy.yml` for GitHub Actions CI/CD deployment.
- **Security & Compliance Guardrails**:
  - Never hardcode API keys or secrets; load via `pydantic-settings` (`backend/app/config.py`).
  - Preserve SHA-256 evidence digest integrity in `AuditEvidenceAgent`.
  - When adding new regulatory controls in `backend/app/frameworks/catalog.py`, always include `control_id`, `framework`, `article_reference`, `weight`, `required_keywords`, and `remediation`.
- **Testing**: Every new endpoint, agent rule, or framework control must have corresponding `pytest` coverage in `backend/tests/`.
