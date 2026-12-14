# System 3 Stress Test

## Objective
Test the synthesis system when a previously successful source becomes unavailable.

## Baseline
- SRC001 reports revenue of ₹120 crore.
- SRC002 reports revenue of ₹135 crore.
- Revenue is classified as Contested.
- Location is Well-Established using SRC001 and SRC002.

## Controlled perturbation
SRC002 is changed from success to failed.
Its findings are removed, and a simulated connection error is recorded.

## Command
```bash
python -c "from copy import deepcopy; from system_3.sources import SOURCES; from system_3.synthesizer import synthesize_sources; import json; data = deepcopy(SOURCES); data[1]['status'] = 'failed'; data[1]['error'] = 'Simulated source failure'; data[1]['findings'] = {}; print(json.dumps(synthesize_sources(data), indent=4, ensure_ascii=False))"
