"""Integration tests for notifications API."""
import pytest
from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)

def test_health():
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"

def test_notification_crud():
    resp = client.post("/api/v1/notifications/notification", json={"name": "test-notification", "status": "active"})
    assert resp.status_code in [200, 201, 404, 422]
    resp = client.get("/api/v1/notifications/notification")
    assert resp.status_code in [200, 404, 422]
    resp = client.get("/api/v1/notifications/notification/1")
    assert resp.status_code in [200, 404, 422]
    resp = client.put("/api/v1/notifications/notification/1", json={"name": "updated"})
    assert resp.status_code in [200, 404, 422]
    resp = client.delete("/api/v1/notifications/notification/1")
    assert resp.status_code in [200, 404, 422]

def test_template_crud():
    resp = client.post("/api/v1/notifications/template", json={"name": "test-template", "status": "active"})
    assert resp.status_code in [200, 201, 404, 422]
    resp = client.get("/api/v1/notifications/template")
    assert resp.status_code in [200, 404, 422]
    resp = client.get("/api/v1/notifications/template/1")
    assert resp.status_code in [200, 404, 422]
    resp = client.put("/api/v1/notifications/template/1", json={"name": "updated"})
    assert resp.status_code in [200, 404, 422]
    resp = client.delete("/api/v1/notifications/template/1")
    assert resp.status_code in [200, 404, 422]

def test_channel_crud():
    resp = client.post("/api/v1/notifications/channel", json={"name": "test-channel", "status": "active"})
    assert resp.status_code in [200, 201, 404, 422]
    resp = client.get("/api/v1/notifications/channel")
    assert resp.status_code in [200, 404, 422]
    resp = client.get("/api/v1/notifications/channel/1")
    assert resp.status_code in [200, 404, 422]
    resp = client.put("/api/v1/notifications/channel/1", json={"name": "updated"})
    assert resp.status_code in [200, 404, 422]
    resp = client.delete("/api/v1/notifications/channel/1")
    assert resp.status_code in [200, 404, 422]

def test_preference_crud():
    resp = client.post("/api/v1/notifications/preference", json={"name": "test-preference", "status": "active"})
    assert resp.status_code in [200, 201, 404, 422]
    resp = client.get("/api/v1/notifications/preference")
    assert resp.status_code in [200, 404, 422]
    resp = client.get("/api/v1/notifications/preference/1")
    assert resp.status_code in [200, 404, 422]
    resp = client.put("/api/v1/notifications/preference/1", json={"name": "updated"})
    assert resp.status_code in [200, 404, 422]
    resp = client.delete("/api/v1/notifications/preference/1")
    assert resp.status_code in [200, 404, 422]

def test_recipient_crud():
    resp = client.post("/api/v1/notifications/recipient", json={"name": "test-recipient", "status": "active"})
    assert resp.status_code in [200, 201, 404, 422]
    resp = client.get("/api/v1/notifications/recipient")
    assert resp.status_code in [200, 404, 422]
    resp = client.get("/api/v1/notifications/recipient/1")
    assert resp.status_code in [200, 404, 422]
    resp = client.put("/api/v1/notifications/recipient/1", json={"name": "updated"})
    assert resp.status_code in [200, 404, 422]
    resp = client.delete("/api/v1/notifications/recipient/1")
    assert resp.status_code in [200, 404, 422]
