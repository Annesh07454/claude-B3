
# Three Systems Reliability Project

## Overview

This repository contains three independent Python systems demonstrating reliability techniques for document processing and information synthesis.

### System 1 — Validation and Human Review

Demonstrates:
- Document validation.
- Controlled retries.
- Risk-based routing.
- Human review for high claim amounts and fraud indicators.

### System 2 — Structured Extraction

Demonstrates:
- Document classification.
- Structured invoice extraction.
- Pydantic schema validation.
- Missing-field handling.
- Arithmetic consistency checks.

### System 3 — Multi-Source Synthesis

Demonstrates:
- Multi-source information collection.
- Source attribution.
- Well-Established, Contested, and Incomplete findings.
- Source failure handling.
- Simulated timeout behavior.

## Project Structure

```text
three_systems_project/
├── system_1/
│   ├── tests/
│   ├── data/
│   └── output/
├── system_2/
│   ├── tests/
│   └── output/
├── system_3/
│   ├── tests/
│   └── output/
├── documentation/
│   ├── reflection-brief.md
│   ├── system1_reflection.md
│   ├── system2_reflection.md
│   ├── system3_reflection.md
│   └── final_synthesis.md
├── evidence/
│   ├── insurance/
│   ├── mortgage/
│   ├── meridian/
│   └── perturbation/
├── requirements.txt
└── README.md
```

## Environment

Verified environment:

- Python 3.10.14
- Linux
- Pytest 9.2.0
- Mypy 2.4.1
- Ruff 0.17.7

## Setup

Activate the virtual environment:

```bash
source .venv/bin/activate
```

Install dependencies:

```bash
pip install -r requirements.txt
```

## Running the Systems

Run System 1:

```bash
PYTHONPATH=. python system_1/main.py
```

Run System 2:

```bash
PYTHONPATH=. python system_2/main.py --verbose
```

Run System 3:

```bash
PYTHONPATH=. python system_3/main.py
```

Simulate a source timeout in System 3:

```bash
PYTHONPATH=. python system_3/main.py --simulate-timeout
```

## Testing

Run all current project tests:

```bash
PYTHONPATH=. pytest system_1/tests system_2/tests system_3/tests -v
```

Run Mypy:

```bash
mypy system_1 system_2 system_3
```

Run Ruff:

```bash
ruff check system_1 system_2 system_3
```

## Verified Results

The current custom implementation produced:

- Pytest: 16 passed.
- Mypy: No issues in 18 source files.
- Ruff: All checks passed.
- Three controlled perturbation experiments completed.
- System 3 timeout simulation completed.

Detailed output is available in the `evidence/` directory.

## Perturbation Experiments

Three controlled comparisons were performed:

1. System 1: Increasing a claim amount from 50,000 to 150,000 changed routing from `auto_approved` to `human_review`.
2. System 2: Changing the stated invoice total from 5,000 to 6,000 changed the result from `consistent` to `discrepancy`.
3. System 3: Changing one source's employee count from 500 to 550 changed the finding from `Well-Established` to `Contested`.

The corresponding command outputs are saved in `evidence/perturbation/`.

## Important Scope and Limitations

This repository contains custom implementations of the three reliability systems.

These implementations have not been verified as reproductions of the separate course reference systems.

The following course reference requirements remain unverified:

- Insurance reference pipeline and its 45 passed, 3 skipped test results.
- Mortgage reference pipeline and its 25 passed test results.
- Meridian supply-chain reference pipeline and its 34 passed test results.
- Required reference-specific calibration, extraction, and delivery-rate results.

The 16 passing tests reported here belong only to the current custom implementation. They must not be interpreted as the course reference test results.

## Reflection

See `documentation/reflection-brief.md` for the detailed project reflection, experiment results, reliability principles, and remaining gaps.
