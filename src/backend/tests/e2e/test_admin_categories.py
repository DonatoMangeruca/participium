from __future__ import annotations
import pytest
from flask.testing import FlaskClient
from participium.models.user import User
from participium.models.enums import Role
from participium.core.security import hash_password
from tests.e2e.fixtures import application, session, client

@pytest.mark.e2e
def test_admin_categories_unauthorized(client: FlaskClient):
    response = client.get("/api/v1/admin/categories")
    assert response.status_code == 401

@pytest.mark.e2e
def test_admin_categories_forbidden_for_citizen(client: FlaskClient, session):
    citizen = User(
        username="citizen_viewer",
        first_name="Citizen",
        last_name="Viewer",
        email="citizen_viewer@test.com",
        password_hash=hash_password("password"),
        role=Role.CITIZEN,
        is_email_verified=True
    )
    session.add(citizen)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "citizen_viewer", "password": "password"})
    
    response = client.get("/api/v1/admin/categories")
    assert response.status_code == 403
