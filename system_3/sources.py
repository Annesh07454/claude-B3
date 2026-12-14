
from typing import Any

SOURCES: list[dict[str, Any]] = [
    {
        "source_id": "SRC001",
        "source_name": "Annual Report",
        "status": "success",
        "findings": {
            "revenue": "₹120 crore",
            "employees": "500",
            "location": "Mumbai",
        },
    },
    {
        "source_id": "SRC002",
        "source_name": "Financial News Report",
        "status": "success",
        "findings": {
            "revenue": "₹135 crore",
            "employees": "500",
            "location": "Mumbai",
        },
    },
    {
        "source_id": "SRC003",
        "source_name": "Company Website",
        "status": "success",
        "findings": {
            "revenue": "Not disclosed",
            "employees": "500",
            "debt": "Not disclosed",
        },
    },
    {
        "source_id": "SRC004",
        "source_name": "Industry Database",
        "status": "failed",
        "error": "Connection timeout",
        "findings": {},
    },
]

