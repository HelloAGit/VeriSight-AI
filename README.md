# VeriSight AI — Multi-Agent Regulatory Compliance & Risk Platform

VeriSight AI is a proposed multi-agent platform for regulatory compliance, risk assessment, and audit preparation across GDPR, the EU AI Act, and ISO/IEC 27001.

## Current status

This repository contains a partial application and deployment configuration. **It cannot yet be built or deployed.** The supplied Dockerfile expects `backend/requirements.txt` and `frontend/`, which are not present. The backend also imports `backend/app/agents/monitoring_agent.py` and `backend/app/agents/risk_agent.py`, which were not supplied. Add these files and any required supporting files before deploying. The supplied CI configuration is saved as `.github/ci-cd.yml` rather than an active workflow.

## Development configuration

The supplied configuration includes a Python 3.11 Dev Container, VS Code launch and test tasks, and Render and Railway deployment definitions. These configurations also depend on the missing application files. Once the missing application files and dependencies are available, the CI configuration can be reviewed and moved to `.github/workflows/ci-cd.yml` to enable it.
