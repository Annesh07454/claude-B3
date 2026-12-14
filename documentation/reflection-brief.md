
# Project Reflection Brief

## 1. Overview

This project implements three independent systems demonstrating reliability techniques for document processing, validation, and information synthesis.

- System 1 demonstrates document validation, controlled retries, and human-in-the-loop routing.
- System 2 demonstrates document classification, structured extraction, schema validation, and arithmetic consistency checks.
- System 3 demonstrates multi-source synthesis, source attribution, uncertainty classification, and source failure handling.

The implementations have been tested using their own test suites. Their results are documented in the evidence directory.

## 2. System 1: Validation and Human Review

System 1 validates incoming records and routes them according to validation results and risk indicators.

The DOC003 example demonstrates that a technically valid record may still require human oversight because its fraud indicator is true.

The system supports:
- Policy-type validation.
- Controlled retries using a correction handler.
- Human review for high claim amounts.
- Human review for fraud indicators.

### Perturbation experiment

The claim amount was changed while all other relevant inputs remained unchanged.

| Scenario | Claim amount | Routing decision |
|---|---:|---|
| Original | 50,000 | auto_approved |
| Changed | 150,000 | human_review |

The changed input triggered the reason `High claim amount`.

Prediction: Increasing the claim amount above the routing threshold would trigger human review.

Result: The observed output matched the prediction.

Evidence: `evidence/perturbation/system1_claim_amount.txt`

**Limitation:** This is a custom insurance-style implementation. It does not reproduce the course reference insurance pipeline, its 45 passed and 3 skipped tests, or the umbrella-by-exclusions calibration report.

## 3. System 2: Structured Extraction

System 2 follows a two-stage document-processing approach:

1. Classify the document.
2. Extract structured information into a validated schema.

Missing information is represented as null instead of being invented.

The schema uses nullable optional fields for information that may not be present. Required line-item fields are validated, and invalid values such as negative quantities are rejected.

### Arithmetic consistency experiment

The original invoice contained two line items:

- 2,000
- 3,000

The calculated total was 5,000.

| Scenario | Stated total | Calculated total | Difference | Status |
|---|---:|---:|---:|---|
| Original | 5,000 | 5,000 | 0 | consistent |
| Changed | 6,000 | 5,000 | -1,000 | discrepancy |

Prediction: Changing the stated total without changing the line items would cause an arithmetic discrepancy.

Result: The observed output matched the prediction.

Evidence: `evidence/perturbation/system2_invoice_total.txt`

**Limitation:** This is a custom invoice extraction implementation. It does not reproduce the course reference mortgage appraisal classification, the required `income_sum_mismatch` values, or the 25 reference tests.

## 4. System 3: Multi-Source Synthesis

System 3 collects findings from multiple sources and preserves their provenance.

It distinguishes between:

- **Well-Established:** Multiple available sources support the same value.
- **Contested:** Sources report conflicting values.
- **Incomplete:** Sufficient evidence is unavailable.

The current implementation preserves conflicting revenue values of ₹120 crore and ₹135 crore instead of averaging them.

It also records a failed source and continues processing the remaining available evidence.

### Source failure experiment

The `--simulate-timeout` option simulates a connection timeout for source SRC004.

Observed behavior:
- The simulated failure is recorded.
- The failed source is identified in the output.
- Remaining available sources continue to be processed.
- The synthesis process completes.

Evidence: `evidence/meridian/timeout_simulation.txt`

### Employee-count perturbation experiment

The original employee count was 500 in all three available sources. The value in SRC001 was temporarily changed to 550 using a deep copy of the source data.

| Scenario | SRC001 | SRC002 | SRC003 | Result |
|---|---:|---:|---:|---|
| Original | 500 | 500 | 500 | Well-Established |
| Changed | 550 | 500 | 500 | Contested |

Prediction: Changing one source value while preserving the other two would produce a contested finding.

Result: The observed output matched the prediction.

The original source data was not modified.

Evidence: `evidence/perturbation/system3_employee_count.txt`

**Limitation:** This is a custom company-investigation implementation. It does not reproduce the course reference Meridian supply-chain investigation, the on-time delivery comparison of 95.0 versus 78.0, or the 34 reference tests.

## 5. Stress Testing and Perturbation Results

Three controlled perturbation experiments were completed.

| System | Changed input | Observed effect |
|---|---|---|
| System 1 | Claim amount: 50,000 to 150,000 | auto_approved to human_review |
| System 2 | Stated total: 5,000 to 6,000 | consistent to discrepancy |
| System 3 | One source employee count: 500 to 550 | Well-Established to Contested |

Each experiment includes an unchanged baseline and a changed-input comparison.

Evidence files:

- `evidence/perturbation/system1_claim_amount.txt`
- `evidence/perturbation/system2_invoice_total.txt`
- `evidence/perturbation/system3_employee_count.txt`

These experiments demonstrate that the systems respond to controlled changes in their inputs.

They are custom-system experiments, not reproductions of the course reference perturbation scenarios.

## 6. Reliability Principles

The implementations demonstrate the following reliability principles:

1. Validate inputs before processing.
2. Route risky records for human review.
3. Use controlled retries when correction is available.
4. Enforce structured output schemas.
5. Check numerical consistency.
6. Preserve missing information rather than inventing values.
7. Preserve source attribution and conflicting evidence.
8. Record source failures without unnecessarily stopping the entire synthesis process.
9. Test behavior under controlled input changes.

## 7. Testing and Code Quality

The following verification results were obtained from the current custom project.

### Combined pytest

Command:

`PYTHONPATH=. pytest system_1/tests system_2/tests system_3/tests -v`

Result:

**16 passed in 0.30s**

### Mypy

Command:

`mypy system_1 system_2 system_3`

Result:

**Success: no issues found in 18 source files**

### Ruff

Command:

`ruff check system_1 system_2 system_3`

Result:

**All checks passed!**

### Environment

- Python: 3.10.14
- Operating system: Linux
- Pytest: 9.2.0
- Mypy: 2.4.1
- Ruff: 0.17.7

The detailed verification outputs are stored in:

- `evidence/full_test_suite.txt`
- `evidence/mypy.txt`
- `evidence/ruff.txt`
- `evidence/environment.txt`

These results verify the current custom implementation only.

## 8. Gaps Against Course Reference Requirements

The current implementations are not equivalent to the course reference systems.

The following requirements remain unverified:

### Insurance reference system
- 45 passed and 3 skipped tests.
- Reference insurance-policy pipeline.
- Umbrella-by-exclusions calibration report.
- Confidence 0.93, accuracy 0.00, and overall 0.291.
- Required reference routing and human-review scenario.

### Mortgage reference system
- 25 passed tests.
- Appraisal classification with verbose classification output.
- `income_sum_mismatch` result with calculated value 9642.17, stated value 10892.17, and delta -1250.0.
- Reference missing-field demonstration.

### Meridian supply-chain reference system
- 34 passed tests.
- Meridian briefing with Well-Established, Contested, and Incomplete sections.
- `on_time_delivery_rate` comparison of 95.0 versus 78.0.
- Reference timeout simulation.

The current project does not claim these reference results as completed.

## 9. Final Reflection

This project demonstrates that reliable automation requires more than producing a successful output.

A dependable system must validate inputs, identify uncertainty, preserve evidence, handle failures, and use human review when automated decisions carry risk.

The three custom implementations demonstrate these principles through document validation, structured extraction, arithmetic checks, multi-source synthesis, failure handling, and controlled perturbation experiments.

The combined test suite and static-analysis checks pass for the current implementations.

However, passing custom tests does not establish that the course reference systems have been reproduced. The reference-system requirements and their exact outputs remain separate completion requirements.

The results in this document are based on observed project executions. No unverified reference-system results are claimed.
