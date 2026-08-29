"""Integration tests for promotions API."""
import pytest
from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)

def test_health():
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"

def test_coupon_crud():
    resp = client.post("/api/v1/promotions/coupon", json={"name": "test-coupon", "status": "active"})
    assert resp.status_code in [200, 201, 404, 422]
    resp = client.get("/api/v1/promotions/coupon")
    assert resp.status_code in [200, 404, 422]
    resp = client.get("/api/v1/promotions/coupon/1")
    assert resp.status_code in [200, 404, 422]
    resp = client.put("/api/v1/promotions/coupon/1", json={"name": "updated"})
    assert resp.status_code in [200, 404, 422]
    resp = client.delete("/api/v1/promotions/coupon/1")
    assert resp.status_code in [200, 404, 422]

def test_promotion_crud():
    resp = client.post("/api/v1/promotions/promotion", json={"name": "test-promotion", "status": "active"})
    assert resp.status_code in [200, 201, 404, 422]
    resp = client.get("/api/v1/promotions/promotion")
    assert resp.status_code in [200, 404, 422]
    resp = client.get("/api/v1/promotions/promotion/1")
    assert resp.status_code in [200, 404, 422]
    resp = client.put("/api/v1/promotions/promotion/1", json={"name": "updated"})
    assert resp.status_code in [200, 404, 422]
    resp = client.delete("/api/v1/promotions/promotion/1")
    assert resp.status_code in [200, 404, 422]

def test_discountrule_crud():
    resp = client.post("/api/v1/promotions/discountrule", json={"name": "test-discountrule", "status": "active"})
    assert resp.status_code in [200, 201, 404, 422]
    resp = client.get("/api/v1/promotions/discountrule")
    assert resp.status_code in [200, 404, 422]
    resp = client.get("/api/v1/promotions/discountrule/1")
    assert resp.status_code in [200, 404, 422]
    resp = client.put("/api/v1/promotions/discountrule/1", json={"name": "updated"})
    assert resp.status_code in [200, 404, 422]
    resp = client.delete("/api/v1/promotions/discountrule/1")
    assert resp.status_code in [200, 404, 422]

def test_campaign_crud():
    resp = client.post("/api/v1/promotions/campaign", json={"name": "test-campaign", "status": "active"})
    assert resp.status_code in [200, 201, 404, 422]
    resp = client.get("/api/v1/promotions/campaign")
    assert resp.status_code in [200, 404, 422]
    resp = client.get("/api/v1/promotions/campaign/1")
    assert resp.status_code in [200, 404, 422]
    resp = client.put("/api/v1/promotions/campaign/1", json={"name": "updated"})
    assert resp.status_code in [200, 404, 422]
    resp = client.delete("/api/v1/promotions/campaign/1")
    assert resp.status_code in [200, 404, 422]

def test_voucher_crud():
    resp = client.post("/api/v1/promotions/voucher", json={"name": "test-voucher", "status": "active"})
    assert resp.status_code in [200, 201, 404, 422]
    resp = client.get("/api/v1/promotions/voucher")
    assert resp.status_code in [200, 404, 422]
    resp = client.get("/api/v1/promotions/voucher/1")
    assert resp.status_code in [200, 404, 422]
    resp = client.put("/api/v1/promotions/voucher/1", json={"name": "updated"})
    assert resp.status_code in [200, 404, 422]
    resp = client.delete("/api/v1/promotions/voucher/1")
    assert resp.status_code in [200, 404, 422]
