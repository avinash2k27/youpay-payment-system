from pydantic import BaseModel, Field, field_validator


class PaymentRequest(BaseModel):
    """Payment request payload matching the YouPay checkout form."""

    name: str = Field(..., description="Cardholder name")
    cardNumber: str = Field(..., description="Card number")
    amount: float = Field(..., ge=1.0, description="Payment amount (minimum $1.00)")

    @field_validator("name", "cardNumber")
    @classmethod
    def must_not_be_blank(cls, value: str) -> str:
        if not value or not value.strip():
            raise ValueError("Field must not be blank")
        return value
