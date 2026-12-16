# Three Official Course Systems — Reliability Capstone

## Project Overview

This repository reproduces and evaluates three official course reference systems. The work focuses on validation, structured extraction, human-in-the-loop routing, provenance-preserving synthesis, controlled perturbations, and reliability evaluation.

The implementations are located in `reference_systems/course-source/`. The `system_1`, `system_2`, and `system_3` directories are earlier custom exercises and are not the official course implementations.

## Official Reference Systems

### 1. Insurance Policy Extraction Pipeline

Location:

`reference_systems/course-source/Build a Validated, Routed Insurance Policy Extraction Pipeline/04-hitl-routing/solution/`

Demonstrations:
- Policy extraction and schema validation.
- Batch processing and independent review.
- Field-level calibration.
- Deterministic routing and human review.
- Full bundled policy pipeline and routing decisions.

Evidence: `evidence/01-policy-pipeline/`

### 2. Mortgage Document Extraction System

Location:

`reference_systems/course-source/Build a Resilient Mortgage Document Extraction System/04-validate-mathematical-consistency/solution/`

Demonstrations:
- Two-pass document classification and extraction.
- Structured schema validation.
- Arithmetic consistency checks.
- Missing and nullable field handling.

Evidence: `evidence/02-mortgage-extraction/`

### 3. Meridian Supply-Chain Risk Investigation

Location:

`reference_systems/course-source/Investigate Supply Chain Risk with Multi-Source Synthesis/03-resilient-coordinator/solution/`

Demonstrations:
- Multi-source investigation and synthesis.
- Well-Established, Contested, and Incomplete findings.
- Source attribution and conflicting metrics.
- Graceful degradation under source timeout.

Evidence: `evidence/03-supply-chain/`

## Environment

- Python: 3.11.14
- Operating system: Ubuntu 20.04.6 LTS
- Test mode: Offline/replay where applicable

See `evidence/environment.txt`.

## Verification Results

| Official system | Tests passed | Skipped |
|---|---:|---:|
| Insurance | 45 | 3 |
| Mortgage | 25 | 0 |
| Supply chain | 34 | 0 |
| **Total** | **104** | **3** |

Ruff and mypy checks passed for all three official systems. Detailed outputs are saved in each system's evidence directory.

The original Insurance reviewer configuration is preserved. Its live reviewer test is skipped when no API key is set because the configured model was retired on 2026-11-30. The offline routing fallback is verified separately: 9 passed.

## Evidence Guide

- `evidence/full_test_suite.txt` — aggregate test and static-check summary.
- `evidence/perturbation-log.md` — controlled input changes, predictions, observed results, and comparisons.
- `evidence/reflection-brief.md` — reflections grounded in the course-system runs.
- `evidence/01-policy-pipeline/` — Insurance test, routing, calibration, and pipeline evidence.
- `evidence/02-mortgage-extraction/` — Mortgage extraction, discrepancy, missing-field, and perturbation evidence.
- `evidence/03-supply-chain/` — Meridian briefing, investigation, tests, and timeout evidence.

## Known Evidence Limitation

The Mortgage perturbation changed the stated monthly total. The altered document did not have a matching offline replay response, and the full automatic extraction attempt did not complete successfully. The changed arithmetic result was independently verified using the course system's actual consistency validator. The command output and result are documented in the perturbation evidence and reflection.

## Earlier Custom Exercises

The top-level `system_1`, `system_2`, and `system_3` directories contain earlier custom exercises. They are not substitutes for the official course reference systems described above and are not used for the official test totals in this README.
