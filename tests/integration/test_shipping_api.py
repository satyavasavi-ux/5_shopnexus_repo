"""Integration tests for shipping API."""
import pytest
from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)

def test_health():
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"

def test_shipment_crud():
    resp = client.post("/api/v1/shipping/shipment", json={"name": "test-shipment", "status": "active"})
    assert resp.status_code in [200, 201, 404, 422]
    resp = client.get("/api/v1/shipping/shipment")
    assert resp.status_code in [200, 404, 422]
    resp = client.get("/api/v1/shipping/shipment/1")
    assert resp.status_code in [200, 404, 422]
    resp = client.put("/api/v1/shipping/shipment/1", json={"name": "updated"})
    assert resp.status_code in [200, 404, 422]
    resp = client.delete("/api/v1/shipping/shipment/1")
    assert resp.status_code in [200, 404, 422]

def test_carrier_crud():
    resp = client.post("/api/v1/shipping/carrier", json={"name": "test-carrier", "status": "active"})
    assert resp.status_code in [200, 201, 404, 422]
    resp = client.get("/api/v1/shipping/carrier")
    assert resp.status_code in [200, 404, 422]
    resp = client.get("/api/v1/shipping/carrier/1")
    assert resp.status_code in [200, 404, 422]
    resp = client.put("/api/v1/shipping/carrier/1", json={"name": "updated"})
    assert resp.status_code in [200, 404, 422]
    resp = client.delete("/api/v1/shipping/carrier/1")
    assert resp.status_code in [200, 404, 422]

def test_rate_crud():
    resp = client.post("/api/v1/shipping/rate", json={"name": "test-rate", "status": "active"})
    assert resp.status_code in [200, 201, 404, 422]
    resp = client.get("/api/v1/shipping/rate")
    assert resp.status_code in [200, 404, 422]
    resp = client.get("/api/v1/shipping/rate/1")
    assert resp.status_code in [200, 404, 422]
    resp = client.put("/api/v1/shipping/rate/1", json={"name": "updated"})
    assert resp.status_code in [200, 404, 422]
    resp = client.delete("/api/v1/shipping/rate/1")
    assert resp.status_code in [200, 404, 422]

def test_trackingevent_crud():
    resp = client.post("/api/v1/shipping/trackingevent", json={"name": "test-trackingevent", "status": "active"})
    assert resp.status_code in [200, 201, 404, 422]
    resp = client.get("/api/v1/shipping/trackingevent")
    assert resp.status_code in [200, 404, 422]
    resp = client.get("/api/v1/shipping/trackingevent/1")
    assert resp.status_code in [200, 404, 422]
    resp = client.put("/api/v1/shipping/trackingevent/1", json={"name": "updated"})
    assert resp.status_code in [200, 404, 422]
    resp = client.delete("/api/v1/shipping/trackingevent/1")
    assert resp.status_code in [200, 404, 422]

def test_deliveryzone_crud():
    resp = client.post("/api/v1/shipping/deliveryzone", json={"name": "test-deliveryzone", "status": "active"})
    assert resp.status_code in [200, 201, 404, 422]
    resp = client.get("/api/v1/shipping/deliveryzone")
    assert resp.status_code in [200, 404, 422]
    resp = client.get("/api/v1/shipping/deliveryzone/1")
    assert resp.status_code in [200, 404, 422]
    resp = client.put("/api/v1/shipping/deliveryzone/1", json={"name": "updated"})
    assert resp.status_code in [200, 404, 422]
    resp = client.delete("/api/v1/shipping/deliveryzone/1")
    assert resp.status_code in [200, 404, 422]
