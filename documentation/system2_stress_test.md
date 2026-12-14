# System 2 Stress Test

## Controlled Perturbation

The stated invoice total was changed while keeping the line items unchanged.

### Original Input

- Line item 1: 2,000
- Line item 2: 3,000
- Calculated total: 5,000
- Stated total: 5,000
- Result: consistent

### Perturbed Input

- Line item 1: 2,000
- Line item 2: 3,000
- Calculated total: 5,000
- Stated total: 5,500
- Result: discrepancy
- Difference: -500

## Comparison

The original invoice passed arithmetic consistency validation because the calculated and stated totals matched.

After increasing only the stated total by 500, the validator reported a discrepancy.

## Conclusion

The controlled perturbation demonstrates that the arithmetic validator detects changes in invoice totals without changing the extracted line items.
