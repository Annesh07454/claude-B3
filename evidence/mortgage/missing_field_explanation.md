# Missing-field handling

The InvoiceData Pydantic schema uses nullable fields with defaults.

- invoice_number, vendor_name, invoice_date and currency use str | None = None. Missing values are accepted and represented as null.
- stated_total uses float | None with a default of None and a non-negative constraint when supplied.
- line_items uses Field(default_factory=list), so an omitted list defaults to an empty list.
- LineItem fields such as description, quantity, unit_price and amount remain subject to their declared validation rules.

In the custom missing_fields_invoice run, vendor_name, invoice_date and currency were returned as null. The record was accepted because these fields are nullable in the schema.
