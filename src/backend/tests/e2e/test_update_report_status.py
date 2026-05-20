from __future__ import annotations
import pytest
from flask.testing import FlaskClient
from participium.models.user import User
from participium.models.enums import Role, ReportStatus
from participium.models.category import Category
from participium.models.report import Report
from participium.core.security import hash_password
from tests.e2e.fixtures import application, session, client

@pytest.mark.e2e
def test_update_report_status_unauthorized(client: FlaskClient):
    response = client.post("/api/v1/operator/reports/1/status", json={"status": "Assigned"})
    assert response.status_code == 401

@pytest.mark.e2e
def test_update_report_status_forbidden_for_citizen(client: FlaskClient, session):
    citizen = User(
        username="citizen_status",
        first_name="Citizen",
        last_name="Status",
        email="citizen_status@test.com",
        password_hash=hash_password("password"),
        role=Role.CITIZEN,
        is_email_verified=True
    )
    session.add(citizen)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "citizen_status", "password": "password"})
    
    response = client.post("/api/v1/operator/reports/1/status", json={"status": "Assigned"})
    assert response.status_code == 403

@pytest.mark.e2e
def test_update_report_status_not_found(client: FlaskClient, session):
    admin = User(
        username="admin_status_1",
        first_name="Admin",
        last_name="Status",
        email="admin_status1@test.com",
        password_hash=hash_password("password"),
        role=Role.ADMIN,
        is_email_verified=True
    )
    session.add(admin)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "admin_status_1", "password": "password"})
    
    response = client.post("/api/v1/operator/reports/9999/status", json={"status": "Assigned"})
    assert response.status_code == 404
