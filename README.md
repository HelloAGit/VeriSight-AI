# VeriSight AI — Multi-Agent Regulatory Compliance & Risk Platform

VeriSight AI is a proposed multi-agent platform for regulatory compliance, risk assessment, and audit preparation across GDPR, the EU AI Act, and ISO/IEC 27001.

## Current status

This repository contains a partial application and deployment configuration. **It cannot yet be built or deployed.** The supplied Dockerfile expects `backend/requirements.txt` and `frontend/`, which are not present. The backend also imports `backend/app/frameworks/catalog.py`, `backend/app/agents/monitoring_agent.py`, and `backend/app/agents/risk_agent.py`, which were not supplied. Add these files and any required supporting files before deploying. The supplied CI configuration is saved as `.github/ci-cd.yml` rather than an active workflow; it also requires a test suite in `backend/tests/`.

## Deploying to Hostman

After restoring the missing application files and dependencies:

1. Connect this repository and select the `main` branch in Hostman. Use the root-level `Dockerfile` to build the service, with the repository root as the build context.
2. Configure Hostman to route traffic to container port `8000`. The Dockerfile starts Uvicorn listening on `0.0.0.0:8000`.
3. Set any needed environment variables in Hostman rather than committing secrets. `.env.example` lists the supplied settings. The intended health endpoint is `/api/v1/health`.
4. Deploy and check the health endpoint and `/docs`. The dashboard requires the missing `frontend/index.html`.

For local deployment, once the missing files exist, run `docker compose up --build` and visit `http://localhost:8000`. The supplied Compose configuration reads `.env.example`.

## Development configuration

The supplied configuration includes a Python 3.11 Dev Container, VS Code launch and test tasks, and Render and Railway deployment definitions. These configurations also depend on the missing application files. Once the test suite and dependencies are available, the CI configuration can be reviewed and moved to `.github/workflows/ci-cd.yml` to enable it.
