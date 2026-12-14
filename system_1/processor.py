
from collections.abc import Callable
from typing import Any

from system_1.validator import validate_document


def process_document(
    document: dict[str, Any],
    max_retries: int = 2,
    retry_handler: Callable[
        [dict[str, Any], list[str]], dict[str, Any]
    ] | None = None,
) -> dict[str, Any]:
    """Validate a document and retry using a correction handler."""

    current_document = document.copy()

    for attempt in range(1, max_retries + 2):
        is_valid, errors = validate_document(current_document)

        if is_valid:
            return {
                "document_id": current_document.get("document_id"),
                "status": "validated",
                "attempts": attempt,
                "errors": [],
                "document": current_document,
            }

        if attempt <= max_retries and retry_handler is not None:
            current_document = retry_handler(current_document, errors)
            continue

        return {
            "document_id": current_document.get("document_id"),
            "status": "failed",
            "attempts": attempt,
            "errors": errors,
            "document": current_document,
        }

    raise RuntimeError("Unexpected processing state")

