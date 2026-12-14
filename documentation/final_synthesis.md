# Final Project Synthesis

## Overview

This project implements three independent systems that demonstrate
different approaches to building reliable document-processing and
information-synthesis workflows.

## System 1: Validation-Driven Processing

System 1 uses validation, controlled retries, and deterministic routing.

It validates incoming documents against required fields and accepted
policy types. When validation fails, a trusted correction can be used
for a retry.

Records with high claim amounts, fraud indicators, or unresolved
validation failures are routed for human review.

The calibration report evaluates validation results by policy type
and field.

**Reliability principle:** Invalid or uncertain data should not silently
pass through an automated workflow.

## System 2: Schema-Enforced Extraction

System 2 uses a two-pass process:

1. Classifies the document.
2. Extracts structured invoice information using a defined schema.

Pydantic validates the extracted structure. The consistency validator
compares the sum of line-item amounts with the stated invoice total.

Missing information remains null rather than being invented.
Arithmetic discrepancies are explicitly reported.

**Reliability principle:** Structured output must be validated, and
arithmetic consistency must be checked rather than assumed.

## System 3: Provenance-Preserving Synthesis

System 3 collects findings from multiple sources and preserves their
source attribution.

It classifies findings as:

- Well-Established: At least two available sources agree.
- Contested: Available sources report conflicting values.
- Incomplete: Information is missing or lacks independent confirmation.

Failed sources are recorded without stopping the entire synthesis.

Conflicting revenue values are preserved with their original source
attributions rather than averaged or silently reconciled.

**Reliability principle:** Information should retain its provenance,
uncertainty, and failure context.

## Comparison of the Three Systems

| System | Main reliability mechanism |
|---|---|
| System 1 | Validation, retries, and human review |
| System 2 | Schema enforcement and arithmetic checks |
| System 3 | Source attribution and conflict preservation |

## Overall Conclusion

The three systems address different failure modes.

System 1 prevents invalid records from silently progressing.
System 2 prevents malformed or mathematically inconsistent
structured data from being treated as correct.
System 3 prevents conflicting or incomplete source information
from being presented as certain.

Together, they demonstrate that reliable automation requires
validation, explicit uncertainty handling, traceability, and
appropriate human oversight.

A reliable system should not simply produce an answer. It should
also make clear what was validated, what remains uncertain, and
where human review or further evidence is required.
