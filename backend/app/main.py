from pathlib import Path
from typing import Dict
from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from app.config import settings
from app.frameworks.catalog import REGULATORY_CONTROLS
from app.models import AssessmentRequest, AssessmentResponse
from app.orchestrator import ComplianceOrchestrator

app = FastAPI(
    title=settings.app_name,
    description="Multi-Agent AI Platform for Regulatory Compliance, Risk Scoring & Audit Automation",
    version="0.1.0-mvp",
)

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=True,
    allow_methods=["*"],
    allow_headers=["*"],
)

orchestrator = ComplianceOrchestrator()
ASSESSMENT_STORE: Dict[str, AssessmentResponse] = {}

FRONTEND_INDEX = Path(__file__).resolve().parents[2] / "frontend" / "index.html"


@app.get("/", include_in_schema=False)
def serve_dashboard():
    if FRONTEND_INDEX.exists():
        return FileResponse(FRONTEND_INDEX)
    return {"message": "VeriSight AI API is running. Visit /docs for OpenAPI documentation."}


@app.get("/api/v1/health")
def health_check():
    return {
        "status": "healthy",
        "service": settings.app_name,
        "environment": settings.app_env,
        "agents_online": [
            "DocumentAnalysisAgent",
            "ContinuousMonitoringAgent",
            "ExplainableRiskAgent",
            "AuditEvidenceAgent",
        ],
    }


@app.get("/api/v1/frameworks")
def list_frameworks():
    return {
        "frameworks": ["GDPR", "EU_AI_ACT", "ISO_27001"],
        "controls_count": len(REGULATORY_CONTROLS),
        "controls": REGULATORY_CONTROLS,
    }


@app.post("/api/v1/assessments/run", response_model=AssessmentResponse)
def run_compliance_assessment(request: AssessmentRequest):
    result = orchestrator.run_assessment(request)
    ASSESSMENT_STORE[result.assessment_id] = result
    return result


@app.get("/api/v1/assessments/{assessment_id}", response_model=AssessmentResponse)
def get_assessment(assessment_id: str):
    if assessment_id not in ASSESSMENT_STORE:
        raise HTTPException(status_code=404, detail="Assessment ID not found.")
    return ASSESSMENT_STORE[assessment_id]
