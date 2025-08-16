from fastapi.testclient import TestClient
from app import app

client = TestClient(app)

def test_valid_ticker():
    response = client.get("/price/AAPL")
    assert response.status_code == 200
    data = response.json()
    assert data["ticker"] == "AAPL"
    assert "closing_prices" in data
    assert len(data["closing_prices"]) > 0
    assert "dates" in data
    assert len(data["dates"]) > 0

def test_invalid_ticker():
    response = client.get("/price/INVALIDTICKER")
    assert response.status_code == 404
    data = response.json()
    assert "detail" in data
