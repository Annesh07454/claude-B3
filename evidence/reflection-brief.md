# Reflection Brief — Evaluation and Observability Capstone

**Name:** Project
**Date:** 2026-12-16

## 0. Environment

- **Operating system:** Ubuntu 20.04.6 LTS (Focal Fossa)
- **Python:** 3.11.14
- **Run date:** 2026-12-16
- **Execution mode:** Primarily offline/replay. The original Insurance course code was restored for the final test run. A separate exploratory bundled-policy and perturbation run used a temporary reviewer-model compatibility update, documented below. The Mortgage perturbation's full CLI replay/auto extraction did not complete successfully; its changed-total behavior was verified separately using the project's actual validator.

## 1. Validated, Routed Insurance Policy Extraction Pipeline

### Test and static-check results

The final official Insurance Policy Extraction Pipeline test suite, run with the original course files restored and the API key unset, completed with **45 passed, 3 skipped**. The three live API tests were skipped. The separate temporary compatibility experiment is not counted as the final official test result.

The offline routing test file completed with **9 passed**.

Static checks:
- Ruff: All checks passed.
- mypy: Success, no issues found in 17 source files.

Evidence:
- `01-policy-pipeline/tests-original-course.txt`
- `01-policy-pipeline/routing-tests.txt`
- `01-policy-pipeline/static-checks.txt`

### Full bundled pipeline run

The full pipeline processed the 10 bundled policy files. It wrote **9 routing decisions**, all 9 of which were `human_review`, and reported **1 escalation**. There were no automatic approvals or spot checks.

`POL-2025-009` was escalated after validation failures. The run's pattern summary identified missing endorsements as a missing-source issue for this policy. `POL-2025-010` was associated with a premium-versus-components consistency pattern.

Evidence:
- `01-policy-pipeline/full-pipeline-run.txt`
- `01-policy-pipeline/routing_decisions.json`

### 1a. Perturbed policy and retry boundary

I copied `POL-2025-001.txt` into the perturbation folder and blanked its `Named Insured` field. I expected the missing required identity information to prevent automatic approval.

The initial perturbed run made two API requests:
- The extraction request returned HTTP 200.
- The independent-review request returned HTTP 404 because the configured model `claude-sonnet-4-5-20250929` had been retired.

I updated the reviewer default to `claude-sonnet-4-6` and updated the corresponding stale model expectation in the test. Backups of both original files were preserved in the evidence folder.

After this compatibility update, the perturbed pipeline completed and wrote one decision for `POL-2025-001`: `human_review`. The independent reviewer disagreed on `deductible` and `coverage_limit`. The run reported 1 human review, 0 automatic approvals, and 0 escalations.

Evidence:
- `01-policy-pipeline/perturbation/POL-2025-001-missing-insured.txt`
- `01-policy-pipeline/perturbation/pipeline-run-updated-model.txt`
- `01-policy-pipeline/perturbation/routing_decisions.json`
- `01-policy-pipeline/reviewer.py.original`
- `01-policy-pipeline/test_us03_review.py.original`

### 1b. Reading a human-review decision

The full bundled routing output provides an actual example: `POL-2025-008`.

In this record:
- Policy type: `other`
- Decision: `human_review`
- Extracted `policy_type` confidence: `0.95`
- Independent reviewer disagreement: `policy_type`
- Routing reason: `reviewer_disagreement=['policy_type']`

Another example is `POL-2025-001` in the full bundled run. Its `endorsements` confidence was `0.85`, below threshold, and the independent reviewer also disagreed on `coverage_limit` and `endorsements`.

These records demonstrate that the routing decision considers more than extraction confidence. An independent reviewer disagreement can send a record to human review even when the extraction confidence is high.

Evidence: `01-policy-pipeline/routing_decisions.json`

### 1c. Calibration and aggregate metrics

The calibration report contains this subgroup:

`umbrella × exclusions: n=2, confidence=0.93, accuracy=0.00, Brier score=0.865`

The overall Brier score is **0.291**.

The subgroup is substantially overconfident: its average predicted confidence is 93%, but its observed accuracy is 0%. Looking only at the aggregate score would hide this weak subgroup. Slicing calibration by policy type and field exposes where confidence is not reliable.

Evidence: `01-policy-pipeline/calibration-report.txt`

## 2. Resilient Mortgage Document Extraction System

### Test and static-check results

The Mortgage Extraction System test suite completed with **25 passed**.

Static checks:
- Ruff: All checks passed.
- mypy: Success, no issues found in 17 source files.

Evidence:
- `02-mortgage-extraction/tests.txt`
- `02-mortgage-extraction/static-checks.txt`

### 2a. Mathematical consistency discrepancy

The `income_sum_mismatch.txt` fixture produced:

- Calculated monthly income: **9642.17**
- Stated monthly income: **10892.17**
- Delta: **-1250.00**
- Consistent: **false**

The extraction structure and data types can be valid while the arithmetic is still wrong. A structured-output schema can validate the shape and types of extracted fields, but it cannot establish that the component amounts add up to the stated total.

The deterministic mathematical validator catches the arithmetic discrepancy. Conversely, arithmetic validation cannot independently determine whether the source document was semantically interpreted correctly or whether an extracted component was assigned to the wrong field.

Evidence: `02-mortgage-extraction/discrepancy-run.txt`

### 2b. Missing fields and nullable schema

The `income_missing_bonus.txt` fixture produced:

- `bonus_monthly: null`
- `bonus_ytd: null`
- `commission_monthly: null`
- `overtime_monthly: null`
- `other_monthly: null`

The missing bonus information remained null rather than being invented as zero. Nullable fields distinguish information that is unavailable from a real monetary value of zero.

The extraction could still be validated without fabricating missing information.

Evidence: `02-mortgage-extraction/missing-field-run.txt`

### 2c. Two-pass extraction and normalization

The informal appraisal fixture contains:

`Gross Living Area: approximately 2,400 sq ft (above-grade finished)`

The extraction normalized this to:

`gross_living_area_sqft: 2400`

The test `test_ac_03_04_informal_sqft_normalized_to_integer` passed. Normalization gives downstream calculations and validation a consistent numeric value even when the source uses informal wording.

Evidence:
- `02-mortgage-extraction/extract-run.txt`
- `appraisal_informal_sqft.txt`, line 37
- `tests/test_us03_prompts.py`, normalization test

### 2d. Perturbed stated total

I changed both occurrences of the stated monthly total in a copied fixture from `10,892.17` to `11,892.17`, without changing the component amounts.

The altered input did not have a matching replay response, and the auto-mode attempt failed extraction validation because `loan.amount` was missing. I therefore ran the project's consistency validator directly against the perturbed values.

It calculated `9642.17` and compared it with the changed stated total `11892.17`, reporting `consistent: False` and a delta of `-2250.0`.

The original fixture's discrepancy was `-1250.0`. The perturbation therefore increased the discrepancy by 1000.00, as expected.

Evidence:
- `02-mortgage-extraction/perturbation/income_sum_perturbed.txt`
- `02-mortgage-extraction/perturbation/perturbation-run.txt`
- `02-mortgage-extraction/perturbation/validator-result.txt`

## 3. Supply Chain Risk Investigation and Multi-Source Synthesis

### Test and static-check results

The Supply Chain Risk System test suite completed with **34 passed**.

Static checks:
- Ruff: All checks passed.
- mypy: Success, no issues found in 14 source files.

Evidence:
- `03-supply-chain/tests.txt`
- `03-supply-chain/static-checks.txt`

### 3a. Conflicting evidence

The Meridian briefing reports two different values for `on_time_delivery_rate`:

- **95.0%** — supplier_audit, as of 2026-04-10
- **78.0%** — logistics, as of 2026-04-05

The metric appears under **Contested**, with an escalation because it is high impact.

Preserving both values and their provenance is safer than arbitrarily selecting one. The dates and sources allow a reviewer to investigate whether the difference reflects reporting periods, methodology, or a genuine performance change.

Evidence: `03-supply-chain/briefing.txt`

### 3b. Simulated source timeout

The perturbation command was:

`python -m supply_chain_risk --offline --simulate-timeout meridian`

Observed result:

`Sources unavailable: logistics unavailable (timeout)`

The coordinator continued and produced a partial briefing. `late_shipment_count` was marked Incomplete because the logistics source timed out. `production_capacity_utilization` also remained Incomplete because no source reported it.

In the normal run, logistics supplied the 78.0% on-time delivery value, which conflicted with the supplier audit's 95.0%. During the timeout, that conflict could not be evaluated because the logistics evidence was unavailable.

A timeout is different from a source successfully returning no information. The first is an access failure; the second is an absence of a reported claim. Keeping these cases distinct prevents unavailable evidence from being mistaken for evidence that nothing happened.

Evidence: `03-supply-chain/timeout-run.txt`

### 3c. Date-aware evidence

The briefing reports `average_lead_time_days` as 12.0 days from two sources:

- supplier_audit, as of 2026-04-10
- logistics, as of 2026-04-05

The values agree, but their reporting dates differ. Retaining the dates helps establish which reporting snapshot each claim represents. A system should not treat claims as interchangeable without preserving their source and date context.

The same principle applies when claims disagree: dates help reviewers understand whether the conflict could be caused by different reporting windows.

Evidence: `03-supply-chain/briefing.txt`

## 4. Synthesis and Reflection

### 4a. Most important principle demonstrated

The most important principle is that valid structured output is not necessarily correct output.

The Mortgage mismatch run demonstrates this: extraction produced usable numeric fields, but the deterministic validator found that the calculated total was 9642.17 while the document stated 10892.17. The system needed a separate validation step to detect the discrepancy.

Evidence: `02-mortgage-extraction/discrepancy-run.txt`

### 4b. Confidence is not correctness

The Insurance calibration report demonstrates that confidence is not the same as correctness. The umbrella exclusions subgroup had 0.93 average confidence but 0.00 observed accuracy.

The full Insurance routing output adds another layer: `POL-2025-008` was sent to human review because the independent reviewer disagreed on `policy_type`, despite extraction confidence of 0.95.

This is why confidence should be combined with calibration, independent review, and deterministic validation rather than used as the only approval criterion.

Evidence:
- `01-policy-pipeline/calibration-report.txt`
- `01-policy-pipeline/routing_decisions.json`

### 4c. Applying these principles in a real workflow

I would apply these principles to an invoice-processing and accounts-payable workflow.

The system would:
1. Extract invoice fields into a validated structured schema.
2. Check invoice totals, tax, and line-item arithmetic deterministically.
3. Compare invoice values with purchase orders and receiving records.
4. Preserve source provenance and dates for every extracted value.
5. Route low-confidence fields, reviewer disagreements, and failed validations to human review.
6. Continue processing unaffected records when one external source is unavailable, while clearly marking incomplete evidence.

I would monitor field-level confidence, calibration, validation failures, source timeouts, retry counts, human-review rates, and disagreements. These measurements would help identify unreliable extraction fields and operational failures before they cause incorrect approvals or payments.

## Overall test summary

| Official system | Passed | Skipped | Ruff | mypy |
|---|---:|---:|---|---|
| Insurance policy pipeline | 45 | 3 | Passed | No issues, 17 files |
| Mortgage extraction | 25 | 0 | Passed | No issues, 17 files |
| Supply chain synthesis | 34 | 0 | Passed | No issues, 14 files |
| **Total** | **104** | **3** | **All passed** | **All passed** |

**Evidence limitations:** The Mortgage perturbation's full CLI replay/auto extraction did not complete successfully because the altered input had no matching replay response and the auto-mode attempt failed validation. Its changed-total behavior was verified separately using the project's actual consistency validator. The temporary Insurance model compatibility experiment is documented, with original files backed up. The final official test result was obtained after restoring those original files; three live API tests were skipped.
