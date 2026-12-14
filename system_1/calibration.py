
import json
from collections import defaultdict
from pathlib import Path
from typing import Any

from system_1.validator import validate_document

CALIBRATION_CASES: list[dict[str, Any]] = [
    {
        "policy_type": "health",
        "document": {
            "document_id": "CAL001",
            "policy_type": "health",
            "claim_amount": 50000,
            "customer_name": "Rahul",
        },
    },
    {
        "policy_type": "health",
        "document": {
            "document_id": "CAL002",
            "policy_type": "health",
            "claim_amount": 50000,
        },
    },
    {
        "policy_type": "vehicle",
        "document": {
            "document_id": "CAL003",
            "policy_type": "vehicle",
            "claim_amount": -100,
            "customer_name": "Priya",
        },
    },
    {
        "policy_type": "vehicle",
        "document": {
            "document_id": "CAL004",
            "policy_type": "unknown",
            "claim_amount": 30000,
            "customer_name": "Amit",
        },
    },
    {
        "policy_type": "property",
        "document": {
            "document_id": "CAL005",
            "policy_type": "property",
            "customer_name": "Neha",
        },
    },
]


def main() -> None:
    results: dict[tuple[str, str], dict[str, int]] = defaultdict(
        lambda: {"passed": 0, "failed": 0}
    )

    for case in CALIBRATION_CASES:
        document = case["document"]
        policy_type = case["policy_type"]

        _is_valid, errors = validate_document(document)

        for field in (
            "document_id",
            "policy_type",
            "claim_amount",
            "customer_name",
        ):
            field_errors = [
                error
                for error in errors
                if field in error.lower().replace(" ", "_")
                or field.replace("_", " ") in error.lower()
            ]

            key = (policy_type, field)

            if field_errors:
                results[key]["failed"] += 1
            else:
                results[key]["passed"] += 1

    report = []

    for (policy_type, field), counts in sorted(results.items()):
        report.append({
            "policy_type": policy_type,
            "field": field,
            "passed": counts["passed"],
            "failed": counts["failed"],
        })

    output_path = Path("system_1/output/calibration_report.json")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(report, indent=4))

    print(json.dumps(report, indent=4))
    print(f"\nCalibration report saved to: {output_path}")


if __name__ == "__main__":
    main()

