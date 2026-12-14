from typing import Any

from system_2.schema import (
    ClassificationResult,
    InvoiceData,
)


def classify_document(text: str) -> ClassificationResult:
    """Pass 1: Classify the document."""
    lowered = text.lower()

    if "invoice" in lowered or "bill to" in lowered:
        document_type = "invoice"
        confidence = 0.98
    else:
        document_type = "unknown"
        confidence = 0.50

    return ClassificationResult(
        document_type=document_type,
        confidence=confidence,
    )


def extract_invoice(text: str) -> InvoiceData:
    """Pass 2: Extract invoice fields into a strict schema."""
    extracted: dict[str, Any] = {
        "invoice_number": None,
        "vendor_name": None,
        "invoice_date": None,
        "line_items": [],
        "stated_total": None,
        "currency": None,
    }

    for line in text.splitlines():
        line = line.strip()

        if line.startswith("Invoice Number:"):
            extracted["invoice_number"] = (
                line.split(":", 1)[1].strip() or None
            )

        elif line.startswith("Vendor:"):
            extracted["vendor_name"] = (
                line.split(":", 1)[1].strip() or None
            )

        elif line.startswith("Date:"):
            extracted["invoice_date"] = (
                line.split(":", 1)[1].strip() or None
            )

        elif line.startswith("Currency:"):
            extracted["currency"] = (
                line.split(":", 1)[1].strip() or None
            )

        elif line.startswith("Total:"):
            value = line.split(":", 1)[1].strip()
            try:
                extracted["stated_total"] = float(value)
            except ValueError:
                extracted["stated_total"] = None

        elif line.startswith("Item:"):
            parts = line.split(":", 1)[1].split("|")

            if len(parts) == 4:
                try:
                    extracted["line_items"].append({
                        "description": parts[0].strip(),
                        "quantity": float(parts[1]),
                        "unit_price": float(parts[2]),
                        "amount": float(parts[3]),
                    })
                except ValueError:
                    continue

    return InvoiceData.model_validate(extracted)
