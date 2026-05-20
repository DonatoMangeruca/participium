from __future__ import annotations
import pytest
from flask.testing import FlaskClient
from participium.models.user import User
from participium.models.enums import Role
from participium.core.security import hash_password
from tests.e2e.fixtures import application, session, client

@pytest.mark.e2e
def test_admin_users_unauthorized(client: FlaskClient):
    response = client.get("/api/v1/admin/users")
    assert response.status_code == 401

@pytest.mark.e2e
def test_admin_users_forbidden_for_citizen(client: FlaskClient, session):
    citizen = User(
        username="citizen_tester",
        first_name="Citizen",
        last_name="Tester",
        email="citizen_tester@test.com",
        password_hash=hash_password("password"),
        role=Role.CITIZEN,
        is_email_verified=True
    )
    session.add(citizen)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "citizen_tester", "password": "password"})
    
    response = client.get("/api/v1/admin/users")
    assert response.status_code == 403

@pytest.mark.e2e
def test_admin_users_success(client: FlaskClient, session):
    admin = User(
        username="admin_lister",
        first_name="Admin",
        last_name="Lister",
        email="admin_lister@test.com",
        password_hash=hash_password("password"),
        role=Role.ADMIN,
        is_email_verified=True
    )
    user2 = User(
        username="other_user",
        first_name="Other",
        last_name="User",
        email="other@test.com",
        password_hash=hash_password("password"),
        role=Role.CITIZEN,
        is_email_verified=True
    )
    session.add(admin)
    session.add(user2)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "admin_lister", "password": "password"})
    
    response = client.get("/api/v1/admin/users")
    assert response.status_code == 200
    data = response.get_json()
    
    assert isinstance(data, list)
    usernames = [u["username"] for u in data]
    assert "admin_lister" in usernames
    assert "other_user" in usernames
    
    # Verify serialization (UserDTO fields)
    first_user = data[0]
    assert "id" in first_user
    assert "username" in first_user
    assert "email" in first_user
    assert "role" in first_user
    assert "is_active" in first_user
