from collections import defaultdict
from typing import Any


def synthesize_sources(sources: list[dict[str, Any]]) -> dict[str, Any]:
    grouped: dict[str, list[dict[str, str]]] = defaultdict(list)
    failed_sources = []

    for source in sources:
        if source["status"] == "failed":
            failed_sources.append({
                "source_id": source["source_id"],
                "source_name": source["source_name"],
                "status": "failed",
                "error": source.get("error", "Unknown error"),
            })
            continue

        for metric, value in source.get("findings", {}).items():
            if value and value.lower() != "not disclosed":
                grouped[metric].append({
                    "source_id": source["source_id"],
                    "source_name": source["source_name"],
                    "value": value,
                })

    all_metrics = set(grouped)

    for source in sources:
        if source["status"] == "success":
            all_metrics.update(source.get("findings", {}).keys())

    findings = []

    for metric in sorted(all_metrics):
        evidence = grouped.get(metric, [])
        values = {item["value"] for item in evidence}

        if not evidence:
            status = "Incomplete"
            explanation = "No source disclosed this information."

        elif len(values) > 1:
            status = "Contested"
            explanation = "Sources report conflicting values."

        elif len(evidence) >= 2:
            status = "Well-Established"
            explanation = "At least two available sources report the same value."

        else:
            status = "Incomplete"
            explanation = (
                "Only one source reported this value; "
                "independent corroboration is unavailable."
            )

        findings.append({
            "metric": metric,
            "status": status,
            "explanation": explanation,
            "evidence": evidence,
        })

    return {
        "findings": findings,
        "failed_sources": failed_sources,
    }
