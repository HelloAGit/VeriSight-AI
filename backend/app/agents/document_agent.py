from typing import Dict, List
from app.frameworks.catalog import REGULATORY_CONTROLS
from app.models import Framework


class DocumentAnalysisAgent:
    """Parses governance policies, DPAs, and AI technical docs to map clauses to regulatory controls."""

    name = "DocumentAnalysisAgent"

    def analyze(self, document_text: str, frameworks: List[Framework]) -> Dict[str, Dict]:
        normalized_text = document_text.lower()
        results: Dict[str, Dict] = {}

        for ctrl in REGULATORY_CONTROLS:
            if ctrl["framework"] not in frameworks:
                continue

            keywords = ctrl.get("required_keywords", [])
            matched = [kw for kw in keywords if kw in normalized_text]
            coverage_ratio = len(matched) / len(keywords) if keywords else 1.0

            results[ctrl["control_id"]] = {
                "matched_keywords": matched,
                "missing_keywords": [kw for kw in keywords if kw not in matched],
                "coverage_ratio": round(coverage_ratio, 2),
                "evidence_excerpt": (
                    f"Document explicitly references: {', '.join(matched)}."
                    if matched
                    else "No explicit policy clause detected in submitted documentation."
                ),
            }

        return results
