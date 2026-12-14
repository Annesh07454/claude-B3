import pytest
from pydantic import ValidationError

from system_2.consistency import validate_consistency
from system_2.extractor import classify_document, extract_invoice
from system_2.schema import InvoiceData


def test_invoice_classification():
    result = classify_document("INVOICE Number: INV001")

    assert result.document_type == "invoice"
    assert result.confidence == 0.98


def test_structured_invoice_extraction():
    text = """INVOICE
Invoice Number: INV001
Vendor: ABC Supplies
Item: Laptop|2|50000|100000
Total: 100000
"""

    invoice = extract_invoice(text)

    assert invoice.invoice_number == "INV001"
    assert invoice.vendor_name == "ABC Supplies"
    assert invoice.stated_total == 100000
    assert len(invoice.line_items) == 1


def test_missing_fields_remain_none():
    invoice = extract_invoice("INVOICE\nInvoice Number: INV003")

    assert invoice.vendor_name is None
    assert invoice.invoice_date is None
    assert invoice.currency is None


def test_arithmetic_discrepancy_detected():
    invoice = {
        "line_items": [
            {"amount": 2000.0},
            {"amount": 3000.0},
        ],
        "stated_total": 6000.0,
    }

    result = validate_consistency(invoice)

    assert result["status"] == "discrepancy"
    assert result["calculated_total"] == 5000.0
    assert result["difference"] == -1000.0


def test_consistent_invoice():
    invoice = {
        "line_items": [{"amount": 500.0}],
        "stated_total": 500.0,
    }

    result = validate_consistency(invoice)

    assert result["status"] == "consistent"


def test_invalid_schema_rejects_negative_quantity():
    with pytest.raises(ValidationError):
        InvoiceData.model_validate({
            "line_items": [{
                "description": "Laptop",
                "quantity": -2,
                "unit_price": 100,
                "amount": 200,
            }]
        })
