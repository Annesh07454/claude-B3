# Project Reflection Brief

## 1. Overview

This project implements three independent systems that demonstrate reliability techniques for document processing and information synthesis.

- System 1 uses validation, controlled retries, and human-in-the-loop routing.
- System 2 uses document classification, structured extraction, schema validation, and arithmetic consistency checks.
- System 3 uses multi-source synthesis, source attribution, uncertainty classification, and failure handling.

## 2. System 1: Validation and Human Review

System 1 validates incoming records and routes them according to their validation status and risk indicators.

The DOC003 example demonstrates why validation and routing are separate decisions. The record passed validation, but its fraud indicator was true. It was therefore routed to human review.

The system demonstrates that a technically valid record can still require human oversight.

**Limitation:** The current implementation uses policy types and claim amounts. It does not reproduce the course reference system's umbrella and exclusions calibration scenario.

## 3. System 2: Structured Extraction

System 2 follows a two-pass process:

1. Classify the document.
2. Extract structured information into a validated schema.

Missing information is represented as null instead of being invented.

The invoice arithmetic example contains line items totaling 5,000 and a stated total of 6,000. The validator identifies a discrepancy of -1,000.

This demonstrates the value of checking extracted information rather than assuming that successful extraction means the data is correct.

**Limitation:** The current implementation processes invoices. It does not reproduce the course reference mortgage appraisal classification and income discrepancy scenario.

## 4. System 3: Multi-Source Synthesis

System 3 collects findings from multiple sources and preserves their provenance.

It distinguishes between:

- Well-Established information supported by multiple sources.
- Contested information where sources disagree.
- Incomplete information where sufficient evidence is unavailable.

For example, two sources report different revenue values: ₹120 crore and ₹135 crore. Both values are preserved rather than averaged.

The system also records a failed source and continues processing the remaining available information.

**Limitation:** The current implementation investigates a company using employee, location, revenue, and debt findings. It does not reproduce the course reference Meridian supply-chain investigation or its on-time delivery comparison.

## 5. Stress Testing

The project documentation describes controlled perturbations:

- System 1: Change a claim amount while keeping other inputs unchanged.
- System 2: Change the stated invoice total while keeping line items unchanged.
- System 3: Simulate a source failure and observe how synthesis handles unavailable information.

These scenarios illustrate how individual input changes can affect system decisions.

The stress-test documents still need complete, recorded command outputs and comparisons before they can be treated as fully demonstrated execution evidence.

## 6. Reliability Principles

The three systems demonstrate complementary reliability principles:

1. Validate inputs before processing.
2. Route uncertain or risky records for human review.
3. Enforce structured output schemas.
4. Check numerical consistency.
5. Preserve missing information instead of fabricating values.
6. Preserve source attribution and conflicting evidence.
7. Record source failures without unnecessarily stopping the entire workflow.

## 7. Testing and Code Quality

The current project verification results are:

- Pytest: 16 tests passed.
- Ruff: All checks passed.
- Mypy: No issues found in 18 source files.
- Python version: 3.10.14.

These results verify the current implementation and its test suite. They do not establish that the course reference systems have been reproduced.

## 8. Gaps Against the Course Reference Requirements

The current project and the expected reference systems are not yet equivalent.

The identified gaps are:

- System 1 needs the reference insurance-policy pipeline and umbrella-by-exclusions calibration results.
- System 2 needs the mortgage appraisal classification, income discrepancy, and missing-field demonstration.
- System 3 needs the Meridian supply-chain investigation, on-time delivery comparison, and timeout simulation.
- The stress tests need actual execution outputs and comparisons.
- The original course reflection template must be checked to ensure that every required question is answered.

No reference-system results are claimed in this brief unless they have actually been reproduced and verified.

## 9. Final Reflection

Building reliable automation requires more than producing a successful output. A dependable system must validate inputs, identify uncertainty, preserve evidence, handle failures, and make appropriate use of human review.

The current project demonstrates these principles through three independent implementations. However, passing its own tests and static checks is not sufficient to demonstrate completion of a different set of course reference-system requirements.

The next step is to reproduce and verify the specified reference scenarios, capture their actual outputs, and complete the required stress tests and reflection template.
