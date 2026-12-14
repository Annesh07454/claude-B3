
from system_1.processor import process_document
from system_1.router import route_document
from system_1.validator import validate_document


def test_valid_document():
    document = {
        "document_id": "TEST001",
        "policy_type": "health",
        "claim_amount": 50000,
        "customer_name": "Rahul",
    }

    valid, errors = validate_document(document)

    assert valid is True
    assert errors == []


def test_invalid_policy_type():
    document = {
        "document_id": "TEST002",
        "policy_type": "unknown",
        "claim_amount": 50000,
        "customer_name": "Priya",
    }

    valid, errors = validate_document(document)

    assert valid is False
    assert "Invalid policy type" in errors


def test_retry_with_trusted_correction():
    document = {
        "document_id": "TEST003",
        "policy_type": "unknown",
        "policy_type_candidate": "health",
        "claim_amount": 50000,
        "customer_name": "Amit",
    }

    def correction_handler(doc, errors):
        corrected = doc.copy()
        if "Invalid policy type" in errors:
            corrected["policy_type"] = doc["policy_type_candidate"]
        return corrected

    result = process_document(
        document,
        max_retries=2,
        retry_handler=correction_handler,
    )

    assert result["status"] == "validated"
    assert result["attempts"] == 2


def test_high_amount_routes_to_human():
    result = {
        "document_id": "TEST004",
        "status": "validated",
        "document": {"claim_amount": 150000},
    }

    decision = route_document(result)

    assert decision["decision"] == "human_review"
    assert "High claim amount" in decision["reasons"]


def test_fraud_flag_routes_to_human():
    result = {
        "document_id": "TEST005",
        "status": "validated",
        "document": {
            "claim_amount": 50000,
            "fraud_flag": True,
        },
    }

    decision = route_document(result)

    assert decision["decision"] == "human_review"
    assert "Fraud indicator detected" in decision["reasons"]

