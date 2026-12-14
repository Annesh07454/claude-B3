# System 2 Stress Test

## Objective

Test whether changing the stated invoice total while keeping the line items unchanged causes the consistency validator to detect a discrepancy.

## Baseline Input

- Chair: 2,000
- Table: 3,000
- Calculated total: 5,000
- Stated total: 5,000

## Perturbed Input

- Chair: 2,000
- Table: 3,000
- Calculated total: 5,000
- Stated total: 5,500

Only the stated total was changed.

## Execution Command

```bash
python -c "from system_2.consistency import validate_consistency; base={'line_items':[{'description':'Chair','amount':2000},{'description':'Table','amount':3000}],'stated_total':5000}; changed={'line_items':[{'description':'Chair','amount':2000},{'description':'Table','amount':3000}],'stated_total':5500}; print('Original:', validate_consistency(base)); print('Perturbed:', validate_consistency(changed))"
```

## Actual Observed Output

```text
Original: {'status': 'consistent', 'calculated_total': 5000, 'stated_total': 5000, 'difference': 0, 'message': 'Line-item sum matches stated total.'}
Perturbed: {'status': 'discrepancy', 'calculated_total': 5000, 'stated_total': 5500, 'difference': -500, 'message': 'Line-item sum does not match stated total.'}
```

## Comparison

| Condition | Stated total | Result | Difference |
|---|---:|---|---:|
| Original | 5,000 | consistent | 0 |
| Perturbed | 5,500 | discrepancy | -500 |

## Conclusion

The consistency validator correctly identifies the discrepancy after the stated total is increased by 500. The line items remain unchanged, demonstrating that the validator detects arithmetic inconsistencies in extracted invoice data.
