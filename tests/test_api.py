from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health_and_injected_service_preserve_api() -> None:
    response = client.post(
        "/orders",
        json={"customer_name": "Anu", "items": [{"name": "Notebook", "quantity": 2, "unit_price": 50}]},
    )
    assert response.status_code == 201
    assert client.get("/orders").json()[-1]["total"] == 100
    assert client.get("/health").json() == {"status": "ok"}


def test_invalid_quantity_returns_422() -> None:
    response = client.post(
        "/orders",
        json={"customer_name": "Anu", "items": [{"name": "Notebook", "quantity": 0, "unit_price": 50}]},
    )
    assert response.status_code == 422
