# System 3 Stress Test

## Objective

Test whether the synthesis system continues operating when a previously successful source becomes unavailable.

## Baseline

- SRC001 reports revenue of ₹120 crore.
- SRC002 reports revenue of ₹135 crore.
- Revenue is classified as Contested.
- Location is Well-Established using SRC001 and SRC002.
- Employees are Well-Established at 500.

## Controlled Perturbation

SRC002 (Financial News Report) was changed from success to failed.

Its findings were removed and the error was set to:

`Simulated connection timeout`

The source data was copied using `deepcopy`, so the original SOURCES data was not modified.

## Execution Command

```bash
python -c "from copy import deepcopy; from system_3.sources import SOURCES; from system_3.synthesizer import synthesize_sources; import json; data=deepcopy(SOURCES); data[1]['status']='failed'; data[1]['error']='Simulated connection timeout'; data[1]['findings']={}; print(json.dumps(synthesize_sources(data), indent=4, ensure_ascii=False))"
```

## Actual Observed Output Summary

- SRC002: failed with `Simulated connection timeout`.
- SRC004: remained failed with `Connection timeout`.
- Employees: Well-Established, value 500, supported by SRC001 and SRC003.
- Location: Incomplete, only SRC001 remained available.
- Revenue: Incomplete, only SRC001 remained available.
- Debt: Incomplete, no source disclosed this information.

## Comparison

| Metric | Baseline | After perturbation |
|---|---|---|
| Employees | Well-Established | Well-Established |
| Location | Well-Established | Incomplete |
| Revenue | Contested | Incomplete |
| Debt | Incomplete | Incomplete |

## Conclusion

The stress test demonstrates that the synthesis system continues operating when a source fails.

It preserves the failed-source information and updates confidence classifications according to the remaining evidence.

The loss of SRC002 removes independent support for location and revenue. Those findings are therefore classified as Incomplete rather than being presented as established facts.

This demonstrates the importance of preserving provenance and adjusting conclusions when evidence becomes unavailable.
