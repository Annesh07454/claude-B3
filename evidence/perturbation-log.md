# Perturbation Log — Three Official Course Systems

## System 1 — Insurance

### Change
Copied the original `POL-2025-001.txt` fixture into the evidence folder and blanked its `Named Insured` field. The original course fixture was preserved.

Commands used:

```bash
cp "/voc/work/three_systems_project/reference_systems/course-source/Build a Validated, Routed Insurance Policy Extraction Pipeline/04-hitl-routing/solution/data/policies/POL-2025-001.txt" \
"/voc/work/three_systems_project/evidence/01-policy-pipeline/perturbation/POL-2025-001-missing-insured.txt"

sed -i 's/^Named Insured:.*/Named Insured:/' \
"/voc/work/three_systems_project/evidence/01-policy-pipeline/perturbation/POL-2025-001-missing-insured.txt"
```

### Prediction
A missing required identity value should prevent automatic approval and require human review.

### Actual result
The initial perturbed run reached extraction, but the independent-review request returned HTTP 404 because the configured model `claude-sonnet-4-5-20250929` had been retired.

The reviewer default was updated to `claude-sonnet-4-6`, and the stale model expectation in the test was updated. Backups of both original files are preserved in `evidence/01-policy-pipeline/`.

The perturbed pipeline was rerun successfully. It wrote one decision for `POL-2025-001`: `human_review`. The independent reviewer disagreed on `deductible` and `coverage_limit`. The run reported 1 human review, 0 automatic approvals, and 0 escalations.

Output: `evidence/01-policy-pipeline/perturbation/pipeline-run-updated-model.txt`

### Unperturbed comparison
The full bundled pipeline processed 10 policy files, wrote 9 decisions, and escalated 1 policy. All 9 written decisions were `human_review`. `POL-2025-009` was escalated after validation failures.

The temporary model-compatibility test run passed 48 tests. After restoring the original course files, the final official test run completed with 45 passed and 3 skipped.

Outputs:
- `evidence/01-policy-pipeline/full-pipeline-run.txt`
- `evidence/01-policy-pipeline/routing_decisions.json`

### Conclusion
The missing-insured perturbation completed after the reviewer-model compatibility update and produced a human-review decision. The original course fixture was preserved, and backups of the modified source and test files are available.

## System 2 — Mortgage

### Change
Copied the original `income_sum_mismatch.txt` fixture into the evidence folder and changed both occurrences of the stated monthly total from `10,892.17` to `11,892.17`. The original course fixture was preserved.

Command used:

```bash
sed -i 's/10,892\.17/11,892.17/g' \
"/voc/work/three_systems_project/evidence/02-mortgage-extraction/perturbation/income_sum_perturbed.txt"
```

### Prediction
Increasing the stated monthly income total by 1,000.00 without changing the component income values should increase the discrepancy reported by the mathematical consistency validator.

### Actual result
The changed document did not have a matching cached replay response. Replay therefore could not complete extraction for the altered input. An auto-mode attempt also failed validation because the expected `loan.amount` field was missing.

To isolate the validator behavior, the project's consistency validator was run directly against the perturbed values. It calculated `9642.17`, compared it with the changed stated total `11892.17`, and reported `consistent: False`, with a discrepancy delta of `-2250.0`.

The direct validator result is saved in `evidence/02-mortgage-extraction/perturbation/validator-result.txt`.

### Unperturbed comparison
The original fixture's normal discrepancy run calculated `9642.17` against the original stated total `10892.17`, producing a delta of `-1250.0`.

The perturbation increased the discrepancy by 1000.00, as predicted. The original fixture was preserved.

### Conclusion
The altered input could not complete the full extraction workflow because no replay response was available for its changed content. However, the direct consistency-validator run confirmed that the changed stated total increased the discrepancy from `-1250.0` to `-2250.0`.

## System 3 — Supply Chain

### Change
Ran the Meridian investigation with the logistics source deliberately configured to simulate a timeout.

Command used:

```bash
python -m supply_chain_risk --offline --simulate-timeout meridian
```

### Prediction
The coordinator should continue the investigation when one source times out, annotate the unavailable source, and produce a partial briefing rather than aborting the entire investigation.

### Actual result
The investigation completed with a partial briefing. The logistics source was marked unavailable because of a timeout. The briefing retained the available source information and marked affected metrics as incomplete.

`late_shipment_count` was incomplete because of the logistics timeout. `production_capacity_utilization` was also incomplete because no source supplied that metric.

The run output is saved in `evidence/03-supply-chain/timeout-run.txt`.

### Unperturbed comparison
The normal Meridian briefing completed with available source data and classified findings into Well-Established, Contested, and Incomplete sections.

For example, `on_time_delivery_rate` had conflicting values: 95.0% from the supplier audit dated 2026-04-10 and 78.0% from logistics dated 2026-04-05. The briefing retained both values with their source attribution under Contested.

The normal briefing is saved in `evidence/03-supply-chain/briefing.txt`.

### Conclusion
The timeout simulation demonstrated graceful degradation. The coordinator continued despite the unavailable logistics source, preserved available evidence, and identified affected metrics as incomplete rather than silently inventing values or aborting the investigation.
