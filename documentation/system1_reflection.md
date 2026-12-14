# System 1 Reflection: Human-in-the-Loop Routing

## Human Review Example

The record DOC003 was routed to human review.

- Policy type: property
- Claim amount: 75,000
- Fraud flag: true
- Validation status: validated
- Routing decision: human_review

## Independent Signal

The fraud flag was the independent signal that caused the human-review decision.

The claim amount was 75,000, which is below the configured high-claim threshold of 100,000. Therefore, the amount alone would not have triggered human review.

However, the fraud indicator was true, so the routing system sent the record for human review.

## Conclusion

This demonstrates deterministic human-in-the-loop routing. A document can pass validation and still require human review because of a separate risk signal. Validation and routing serve different purposes.
