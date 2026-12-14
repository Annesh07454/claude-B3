
import json
from pathlib import Path
from typing import Any

from system_1.processor import process_document
from system_1.router import route_document


def retry_handler(
    document: dict[str, Any],
    errors: list[str],
) -> dict[str, Any]:
    """Retry using a candidate extracted from the source document."""

    corrected = document.copy()

    if "Invalid policy type" in errors:
        candidate = corrected.get("policy_type_candidate")

        if candidate in {"health", "vehicle", "property"}:
            corrected["policy_type"] = candidate

    return corrected


def main() -> None:
    documents = [
        {
            "document_id": "DOC001",
            "policy_type": "health",
            "claim_amount": 50000,
            "customer_name": "Rahul",
        },
        {
            "document_id": "DOC002",
            "policy_type": "vehicle",
            "claim_amount": 150000,
            "customer_name": "Priya",
        },
        {
            "document_id": "DOC003",
            "policy_type": "property",
            "claim_amount": 75000,
            "customer_name": "Amit",
            "fraud_flag": True,
        },
        {
            "document_id": "DOC004",
            "policy_type": "unknown",
            "policy_type_candidate": "health",
            "claim_amount": 30000,
            "customer_name": "Neha",
        },
    ]

    decisions = []

    for document in documents:
        result = process_document(
            document,
            max_retries=2,
            retry_handler=retry_handler,
        )

        decision = route_document(result)

        decisions.append({
            "processing_result": result,
            "routing_decision": decision,
        })

    output_path = Path("system_1/output/routing_decisions.json")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(decisions, indent=4))

    print(json.dumps(decisions, indent=4))
    print(f"\nRouting decisions saved to: {output_path}")


if __name__ == "__main__":
    main()

