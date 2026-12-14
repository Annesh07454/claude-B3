# System 1 Stress Test

## Objective

Test whether a small change in claim amount changes the routing decision.

## Baseline Input

- Document ID: STRESS001
- Validation status: validated
- Claim amount: 100,000

## Perturbed Input

- Document ID: STRESS001
- Validation status: validated
- Claim amount: 100,001

Only the claim amount was changed.

## Execution Command

```bash
python -c "from system_1.router import route_document; base={'document_id':'STRESS001','status':'validated','document':{'claim_amount':100000}}; changed={'document_id':'STRESS001','status':'validated','document':{'claim_amount':100001}}; print('Original:', route_document(base)); print('Perturbed:', route_document(changed))"
```

## Actual Observed Output

```text
Original: {'document_id': 'STRESS001', 'decision': 'auto_approved', 'reasons': []}
Perturbed: {'document_id': 'STRESS001', 'decision': 'human_review', 'reasons': ['High claim amount']}
```

## Comparison

| Condition | Claim amount | Routing decision |
|---|---:|---|
| Original | 100,000 | auto_approved |
| Perturbed | 100,001 | human_review |

The increase of one unit changed the decision from automatic approval to human review.

## Conclusion

The stress test confirms that the routing system responds to the configured high-claim threshold. A small input change can alter the decision, demonstrating the importance of threshold configuration and human oversight.
