
from typing import Any


def route_document(
    result: dict[str, Any],
) -> dict[str, Any]:
    """Decide whether a document needs human review."""

    document = result.get("document", {})
    reasons: list[str] = []

    if result["status"] == "failed":
        reasons.append("Validation failed")

    if document.get("claim_amount", 0) > 100000:
        reasons.append("High claim amount")

    if document.get("fraud_flag") is True:
        reasons.append("Fraud indicator detected")

    if reasons:
        decision = "human_review"
    else:
        decision = "auto_approved"

    return {
        "document_id": result.get("document_id"),
        "decision": decision,
        "reasons": reasons,
    }

