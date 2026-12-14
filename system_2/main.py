import json
from pathlib import Path

from system_2.consistency import validate_consistency
from system_2.extractor import classify_document, extract_invoice

SAMPLE_INVOICES = [
    {
        "name": "consistent_invoice",
        "text": """INVOICE
Invoice Number: INV001
Vendor: ABC Supplies
Date: 2026-12-14
Currency: INR
Item: Laptop|2|50000|100000
Item: Mouse|2|500|1000
Total: 101000
""",
    },
    {
        "name": "discrepancy_invoice",
        "text": """INVOICE
Invoice Number: INV002
Vendor: XYZ Traders
Date: 2026-12-14
Currency: INR
Item: Chair|2|1000|2000
Item: Table|1|3000|3000
Total: 6000
""",
    },
    {
        "name": "missing_fields_invoice",
        "text": """INVOICE
Invoice Number: INV003
Item: Notebook|5|100|500
Total: 500
""",
    },
]


def main() -> None:
    results = []

    for sample in SAMPLE_INVOICES:
        classification = classify_document(sample["text"])

        if classification.document_type != "invoice":
            results.append({
                "name": sample["name"],
                "classification": classification.model_dump(),
                "status": "skipped",
            })
            continue

        invoice = extract_invoice(sample["text"])
        consistency = validate_consistency(invoice.model_dump())

        results.append({
            "name": sample["name"],
            "classification": classification.model_dump(),
            "extraction": invoice.model_dump(),
            "consistency": consistency,
        })

    output_path = Path("system_2/output/extraction_results.json")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(json.dumps(results, indent=4))

    print(json.dumps(results, indent=4))
    print(f"\nResults saved to: {output_path}")


if __name__ == "__main__":
    main()
