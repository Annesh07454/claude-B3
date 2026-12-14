
from typing import Any

REQUIRED_FIELDS = [
    "document_id",
    "policy_type",
    "claim_amount",
    "customer_name",
]


def validate_document(document: dict[str, Any]) -> tuple[bool, list[str]]:
    """Validate a document and return its status and errors."""
    errors: list[str] = []

    for field in REQUIRED_FIELDS:
        if field not in document or document[field] is None:
            errors.append(f"Missing required field: {field}")

    if "claim_amount" in document:
        amount = document["claim_amount"]
        if not isinstance(amount, (int, float)) or amount <= 0:
            errors.append("Claim amount must be a positive number")

    if "policy_type" in document:
        allowed_types = {"health", "vehicle", "property"}
        if document["policy_type"] not in allowed_types:
            errors.append("Invalid policy type")

    return len(errors) == 0, errors

