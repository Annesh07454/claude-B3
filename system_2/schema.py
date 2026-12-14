from pydantic import BaseModel, Field


class LineItem(BaseModel):
    description: str
    quantity: float = Field(gt=0)
    unit_price: float = Field(ge=0)
    amount: float = Field(ge=0)


class InvoiceData(BaseModel):
    invoice_number: str | None = None
    vendor_name: str | None = None
    invoice_date: str | None = None
    line_items: list[LineItem] = Field(default_factory=list)
    stated_total: float | None = Field(default=None, ge=0)
    currency: str | None = None


class ClassificationResult(BaseModel):
    document_type: str
    confidence: float = Field(ge=0, le=1)

