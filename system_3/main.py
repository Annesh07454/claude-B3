import argparse
import json
from pathlib import Path
from typing import Any

from system_3.sources import SOURCES
from system_3.synthesizer import synthesize_sources


def create_briefing(results: dict[str, Any]) -> str:
    lines = ["# Company Investigation Briefing", ""]

    sections = [
        ("Well-Established", "Well-Established"),
        ("Contested", "Contested"),
        ("Incomplete", "Incomplete"),
    ]

    for heading, status in sections:
        lines.append(f"## {heading}")
        lines.append("")

        findings = [
            item for item in results["findings"]
            if item["status"] == status
        ]

        if not findings:
            lines.append("No findings in this category.")
            lines.append("")

        for finding in findings:
            lines.append(f"### {finding['metric'].title()}")
            lines.append(finding["explanation"])
            lines.append("")

            for evidence in finding["evidence"]:
                lines.append(
                    f"- {evidence['source_name']} "
                    f"({evidence['source_id']}): {evidence['value']}"
                )

            lines.append("")

    lines.append("## Failed Sources")
    lines.append("")

    if not results["failed_sources"]:
        lines.append("No source failures.")
    else:
        for source in results["failed_sources"]:
            lines.append(
                f"- {source['source_name']} ({source['source_id']}): "
                f"{source['error']}"
            )

    lines.append("")
    lines.append(
        "Note: Conflicting values are preserved with their source "
        "attribution. No unsupported value is selected or averaged."
    )

    return "\n".join(lines)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument(
        "--simulate-timeout",
        action="store_true",
        help="Simulate a timeout from the industry database.",
    )
    args = parser.parse_args()

    sources = [dict(source) for source in SOURCES]

    if args.simulate_timeout:
        for source in sources:
            if source["source_id"] == "SRC004":
                source["status"] = "failed"
                source["error"] = "Simulated connection timeout"
                print("SIMULATION: Industry Database timeout triggered.")

    results = synthesize_sources(sources)

    output_dir = Path("system_3/output")
    output_dir.mkdir(parents=True, exist_ok=True)

    json_path = output_dir / "investigation_results.json"
    briefing_path = output_dir / "briefing.md"

    json_path.write_text(
        json.dumps(results, indent=4, ensure_ascii=False),
        encoding="utf-8",
    )

    briefing = create_briefing(results)
    briefing_path.write_text(briefing, encoding="utf-8")

    print("INVESTIGATION RESULTS")
    print(json.dumps(results, indent=4, ensure_ascii=False))
    print("\nBRIEFING")
    print(briefing)
    print("\nSaved files:")
    print(json_path)
    print(briefing_path)


if __name__ == "__main__":
    main()
