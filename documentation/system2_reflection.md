# System 2 Reflection: Structured Extraction

## Two-Pass Extraction

The system uses two passes.

1. The first pass classifies the document as an invoice or unknown document.
2. The second pass extracts invoice information into a Pydantic schema.

The schema enforces expected data types and constraints.

## Missing Field Behavior

In the third sample invoice, the vendor name, invoice date, and currency were not provided.

The extraction result represented these fields as null.

The system does not invent missing information because fabricated values could create incorrect business records and unreliable decisions.

Using null makes the absence of information explicit and allows a later process or human reviewer to investigate.

## Arithmetic Consistency

The second invoice contained two line items:

- Chair: 2,000
- Table: 3,000

The calculated total was 5,000, while the stated total was 6,000.

The validator reported a discrepancy of -1,000.

This demonstrates how arithmetic validation can identify inconsistencies even when the document has been successfully classified and extracted.

## Conclusion

Schema enforcement protects the structure of extracted data, while arithmetic validation checks numerical consistency. Missing information remains explicitly unknown rather than being fabricated.
