from typing import Any


def validate_consistency(
    invoice: dict[str, Any],
) -> dict[str, Any]:
    """Compare line-item sum with the stated invoice total."""

    line_items = invoice.get("line_items", [])
    stated_total = invoice.get("stated_total")

    calculated_total = sum(
        item["amount"] for item in line_items
    )

    if stated_total is None:
        return {
            "status": "incomplete",
            "calculated_total": calculated_total,
            "stated_total": None,
            "message": "Stated total is missing.",
        }

    difference = round(calculated_total - stated_total, 2)

    if difference == 0:
        status = "consistent"
        message = "Line-item sum matches stated total."
    else:
        status = "discrepancy"
        message = "Line-item sum does not match stated total."

    return {
        "status": status,
        "calculated_total": calculated_total,
        "stated_total": stated_total,
        "difference": difference,
        "message": message,
    }
