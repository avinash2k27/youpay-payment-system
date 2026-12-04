from pathlib import Path

from fastapi import FastAPI
from fastapi.responses import FileResponse
from fastapi.staticfiles import StaticFiles

from app.models import PaymentRequest
from app.service import PaymentService

BASE_DIR = Path(__file__).resolve().parent.parent
STATIC_DIR = BASE_DIR / "static"

app = FastAPI(title="YouPay", description="YouPay Payment Processing API")
payment_service = PaymentService()

app.mount("/static", StaticFiles(directory=str(STATIC_DIR)), name="static")


@app.get("/", include_in_schema=False)
def serve_checkout_gui() -> FileResponse:
    """Serve the YouPay one-page checkout GUI."""
    return FileResponse(STATIC_DIR / "index.html")


@app.post("/api/payment", response_model=bool)
def process_payment(payment_request: PaymentRequest) -> bool:
    """Validate and process a payment request."""
    return payment_service.process_payment(payment_request)
