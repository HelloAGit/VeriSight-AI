from fastapi.testclient import TestClient
from app.main import app

client = TestClient(app)


def test_health_endpoint():
    res = client.get("/api/v1/health")
    assert res.status_code == 200
    data = res.json()
    assert data["status"] == "healthy"
    assert len(data["agents_online"]) == 4


def test_multi_agent_assessment_pipeline():
    payload = {
        "organization_name": "NovaHealth AI SME",
        "industry": "Digital Health",
        "frameworks": ["GDPR", "EU_AI_ACT", "ISO_27001"],
        "policy_document_text": (
            "Our organization enforces lawful basis, purpose limitation, and data minimization under GDPR. "
            "Users may exercise their right to erasure and data subject access request at any time. "
            "All databases use AES encryption and pseudonymization. "
            "Our AI models undergo continuous risk management, bias testing, and fairness evaluation, "
            "with full transparency and AI disclosure notices. Human oversight and override controls are active. "
            "Role-based access control, least privilege, and centralized logging with an immutable audit trail are maintained."
        ),
        "telemetry": {
            "encryption_at_rest": True,
            "encryption_in_transit": True,
            "mfa_enforced": False,
            "audit_logging_enabled": True,
            "data_retention_days": 365,
            "human_oversight_enabled": True,
            "ai_model_risk_tier": "high",
            "incident_response_tested_days_ago": 60,
        },
    }

    res = client.post("/api/v1/assessments/run", json=payload)
    assert res.status_code == 200
    body = res.json()

    assert body["organization_name"] == "NovaHealth AI SME"
    assert len(body["agent_traces"]) == 4
    assert body["audit_package"]["total_controls_evaluated"] == 8
    assert body["risk_report"]["overall_score"] > 0
    assert any("ISO27001-A5.15" in attr["factor"] for attr in body["risk_report"]["attributions"])

    get_res = client.get(f"/api/v1/assessments/{body['assessment_id']}")
    assert get_res.status_code == 200
