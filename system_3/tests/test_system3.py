from system_3.sources import SOURCES
from system_3.synthesizer import synthesize_sources


def test_matching_values_are_well_established():
    results = synthesize_sources(SOURCES)

    employees = next(
        item for item in results["findings"]
        if item["metric"] == "employees"
    )

    assert employees["status"] == "Well-Established"
    assert len(employees["evidence"]) == 3


def test_conflicting_revenue_values_are_preserved():
    results = synthesize_sources(SOURCES)

    revenue = next(
        item for item in results["findings"]
        if item["metric"] == "revenue"
    )

    assert revenue["status"] == "Contested"

    values = {
        item["value"] for item in revenue["evidence"]
    }

    assert values == {"₹120 crore", "₹135 crore"}


def test_undisclosed_debt_is_incomplete():
    results = synthesize_sources(SOURCES)

    debt = next(
        item for item in results["findings"]
        if item["metric"] == "debt"
    )

    assert debt["status"] == "Incomplete"
    assert debt["evidence"] == []


def test_failed_source_is_annotated():
    results = synthesize_sources(SOURCES)

    failed = results["failed_sources"]

    assert len(failed) == 1
    assert failed[0]["source_id"] == "SRC004"
    assert failed[0]["error"] == "Connection timeout"


def test_failed_source_does_not_abort_synthesis():
    results = synthesize_sources(SOURCES)

    metrics = {
        item["metric"] for item in results["findings"]
    }

    assert "employees" in metrics
    assert "revenue" in metrics
    assert "debt" in metrics
