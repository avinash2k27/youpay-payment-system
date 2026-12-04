from typing import Optional

from app.models import PaymentRequest


class PaymentService:
    """Simulates payment processing for YouPay."""

    def process_payment(self, request: Optional[PaymentRequest]) -> bool:
        """Return True for Visa-like card numbers starting with '4', otherwise False."""
        if request is None or not request.cardNumber:
            return False
        return request.cardNumber.strip().startswith("4")
