from __future__ import annotations
import pytest
from participium.models.user import User
from participium.models.enums import Role, ReportStatus
from participium.models.category import Category
from participium.models.report import Report
from participium.core.security import hash_password
from participium.database import get_session

@pytest.mark.e2e
def test_admin_stats_unauthorized(client):
    response = client.get("/api/v1/admin/stats")
    assert response.status_code == 401

@pytest.mark.e2e
def test_admin_stats_access_denied_for_citizen(client, application):
    # Login as demo citizen
    login_res = client.post("/api/v1/auth/login", json={
        "identifier": "citizen",
        "password": "Citizen123!"
    })
    assert login_res.status_code == 200
    
    response = client.get("/api/v1/admin/stats")
    assert response.status_code == 403

@pytest.mark.e2e
def test_admin_stats_basic(client, application):
    # Login as demo admin
    login_res = client.post("/api/v1/auth/login", json={
        "identifier": "admin",
        "password": "Admin123!"
    })
    assert login_res.status_code == 200
    
    response = client.get("/api/v1/admin/stats")
    assert response.status_code == 200
    data = response.get_json()
    assert "reports_by_status" in data
    assert "reports_by_type" in data
    assert "reports_by_reporter" in data
    assert "top_1_percent_by_type" in data
    assert "top_5_percent_by_type" in data
