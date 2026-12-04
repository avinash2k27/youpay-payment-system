from fastapi.testclient import TestClient

from app.main import app
from app.models import PaymentRequest
from app.service import PaymentService

client = TestClient(app)


def test_gui_loads():
    response = client.get("/")
    assert response.status_code == 200
    assert "YouPay" in response.text


def test_service_approves_visa_card():
    service = PaymentService()
    req = PaymentRequest(name="Jane Doe", cardNumber="4111222233334444", amount=150.0)
    assert service.process_payment(req) is True


def test_service_rejects_non_visa_card():
    service = PaymentService()
    req = PaymentRequest(name="Jane Doe", cardNumber="5111222233334444", amount=150.0)
    assert service.process_payment(req) is False


def test_service_rejects_none():
    service = PaymentService()
    assert service.process_payment(None) is False


def test_api_payment_valid_visa_returns_true():
    response = client.post(
        "/api/payment",
        json={"name": "Jane Doe", "cardNumber": "4111222233334444", "amount": 150.0},
    )
    assert response.status_code == 200
    assert response.json() is True


def test_api_payment_valid_non_visa_returns_false():
    response = client.post(
        "/api/payment",
        json={"name": "Jane Doe", "cardNumber": "5111222233334444", "amount": 150.0},
    )
    assert response.status_code == 200
    assert response.json() is False


def test_api_payment_invalid_payload_returns_422():
    response = client.post(
        "/api/payment",
        json={"name": "", "cardNumber": "", "amount": 0},
    )
    assert response.status_code == 422
