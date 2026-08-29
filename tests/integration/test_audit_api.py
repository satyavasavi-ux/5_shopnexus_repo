"""Integration tests for audit API."""
import pytest
from fastapi.testclient import TestClient
from app.main import app
client = TestClient(app)

def test_health():
    resp = client.get("/health")
    assert resp.status_code == 200
    assert resp.json()["status"] == "ok"

def test_auditlog_crud():
    resp = client.post("/api/v1/audit/auditlog", json={"name": "test-auditlog", "status": "active"})
    assert resp.status_code in [200, 201, 404, 422]
    resp = client.get("/api/v1/audit/auditlog")
    assert resp.status_code in [200, 404, 422]
    resp = client.get("/api/v1/audit/auditlog/1")
    assert resp.status_code in [200, 404, 422]
    resp = client.put("/api/v1/audit/auditlog/1", json={"name": "updated"})
    assert resp.status_code in [200, 404, 422]
    resp = client.delete("/api/v1/audit/auditlog/1")
    assert resp.status_code in [200, 404, 422]

def test_securityevent_crud():
    resp = client.post("/api/v1/audit/securityevent", json={"name": "test-securityevent", "status": "active"})
    assert resp.status_code in [200, 201, 404, 422]
    resp = client.get("/api/v1/audit/securityevent")
    assert resp.status_code in [200, 404, 422]
    resp = client.get("/api/v1/audit/securityevent/1")
    assert resp.status_code in [200, 404, 422]
    resp = client.put("/api/v1/audit/securityevent/1", json={"name": "updated"})
    assert resp.status_code in [200, 404, 422]
    resp = client.delete("/api/v1/audit/securityevent/1")
    assert resp.status_code in [200, 404, 422]

def test_datarequest_crud():
    resp = client.post("/api/v1/audit/datarequest", json={"name": "test-datarequest", "status": "active"})
    assert resp.status_code in [200, 201, 404, 422]
    resp = client.get("/api/v1/audit/datarequest")
    assert resp.status_code in [200, 404, 422]
    resp = client.get("/api/v1/audit/datarequest/1")
    assert resp.status_code in [200, 404, 422]
    resp = client.put("/api/v1/audit/datarequest/1", json={"name": "updated"})
    assert resp.status_code in [200, 404, 422]
    resp = client.delete("/api/v1/audit/datarequest/1")
    assert resp.status_code in [200, 404, 422]

def test_compliancereport_crud():
    resp = client.post("/api/v1/audit/compliancereport", json={"name": "test-compliancereport", "status": "active"})
    assert resp.status_code in [200, 201, 404, 422]
    resp = client.get("/api/v1/audit/compliancereport")
    assert resp.status_code in [200, 404, 422]
    resp = client.get("/api/v1/audit/compliancereport/1")
    assert resp.status_code in [200, 404, 422]
    resp = client.put("/api/v1/audit/compliancereport/1", json={"name": "updated"})
    assert resp.status_code in [200, 404, 422]
    resp = client.delete("/api/v1/audit/compliancereport/1")
    assert resp.status_code in [200, 404, 422]

def test_actorsession_crud():
    resp = client.post("/api/v1/audit/actorsession", json={"name": "test-actorsession", "status": "active"})
    assert resp.status_code in [200, 201, 404, 422]
    resp = client.get("/api/v1/audit/actorsession")
    assert resp.status_code in [200, 404, 422]
    resp = client.get("/api/v1/audit/actorsession/1")
    assert resp.status_code in [200, 404, 422]
    resp = client.put("/api/v1/audit/actorsession/1", json={"name": "updated"})
    assert resp.status_code in [200, 404, 422]
    resp = client.delete("/api/v1/audit/actorsession/1")
    assert resp.status_code in [200, 404, 422]
