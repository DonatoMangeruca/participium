from __future__ import annotations
import pytest
from flask.testing import FlaskClient
from participium.models.user import User
from participium.models.enums import Role
from participium.core.security import hash_password
from tests.e2e.fixtures import application, session, client

@pytest.mark.e2e
def test_create_category_unauthorized(client: FlaskClient):
    response = client.post("/api/v1/admin/categories", json={"name": "New Category"})
    assert response.status_code == 401

@pytest.mark.e2e
def test_create_category_forbidden_for_citizen(client: FlaskClient, session):
    citizen = User(
        username="citizen_creator",
        first_name="Citizen",
        last_name="Creator",
        email="citizen_creator@test.com",
        password_hash=hash_password("password"),
        role=Role.CITIZEN,
        is_email_verified=True
    )
    session.add(citizen)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "citizen_creator", "password": "password"})
    
    response = client.post("/api/v1/admin/categories", json={"name": "New Category"})
    assert response.status_code == 403
