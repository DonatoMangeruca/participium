from __future__ import annotations
import pytest
from flask.testing import FlaskClient
from participium.models.user import User
from participium.models.enums import Role
from participium.core.security import hash_password
from tests.e2e.fixtures import application, session, client

@pytest.mark.e2e
def test_create_admin_user_unauthorized(client: FlaskClient):
    response = client.post("/api/v1/admin/users", json={"username": "new_user"})
    assert response.status_code == 401

@pytest.mark.e2e
def test_create_admin_user_forbidden_for_citizen(client: FlaskClient, session):
    citizen = User(
        username="citizen_admin_test",
        first_name="Citizen",
        last_name="Test",
        email="citizen_admin@test.com",
        password_hash=hash_password("password"),
        role=Role.CITIZEN,
        is_email_verified=True
    )
    session.add(citizen)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "citizen_admin_test", "password": "password"})
    
    response = client.post("/api/v1/admin/users", json={"username": "new_user"})
    assert response.status_code == 403

@pytest.mark.e2e
def test_create_admin_user_validation_missing_fields(client: FlaskClient, session):
    admin = User(
        username="admin_user_test",
        first_name="Admin",
        last_name="Test",
        email="admin_user@test.com",
        password_hash=hash_password("password"),
        role=Role.ADMIN,
        is_email_verified=True
    )
    session.add(admin)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "admin_user_test", "password": "password"})
    
    # Missing email, password, etc.
    response = client.post("/api/v1/admin/users", json={"username": "incomplete"})
    assert response.status_code == 400
    assert "Missing required fields" in response.get_json()["error"]

@pytest.mark.e2e
def test_create_admin_user_validation_duplicate(client: FlaskClient, session):
    admin = User(
        username="admin_user_test_2",
        first_name="Admin",
        last_name="Test",
        email="admin2@test.com",
        password_hash=hash_password("password"),
        role=Role.ADMIN,
        is_email_verified=True
    )
    existing = User(
        username="existing_user",
        first_name="Existing",
        last_name="User",
        email="existing@test.com",
        password_hash=hash_password("password"),
        role=Role.CITIZEN,
        is_email_verified=True
    )
    session.add(admin)
    session.add(existing)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "admin_user_test_2", "password": "password"})
    
    # Duplicate username
    response = client.post("/api/v1/admin/users", json={
        "username": "existing_user",
        "first_name": "F", "last_name": "L",
        "email": "unique@test.com", "password": "p", "role": "citizen"
    })
    assert response.status_code == 400
    assert "Username already in use" in response.get_json()["error"]
    
    # Duplicate email
    response = client.post("/api/v1/admin/users", json={
        "username": "unique_user",
        "first_name": "F", "last_name": "L",
        "email": "existing@test.com", "password": "p", "role": "citizen"
    })
    assert response.status_code == 400
    assert "Email already in use" in response.get_json()["error"]
