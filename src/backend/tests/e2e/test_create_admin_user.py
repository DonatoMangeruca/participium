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

@pytest.mark.e2e
def test_create_admin_user_success_admin(client: FlaskClient, session):
    admin = User(
        username="admin_boss",
        first_name="Admin",
        last_name="Boss",
        email="boss@test.com",
        password_hash=hash_password("password"),
        role=Role.ADMIN,
        is_email_verified=True
    )
    session.add(admin)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "admin_boss", "password": "password"})
    
    payload = {
        "username": "new_admin",
        "first_name": "New",
        "last_name": "Admin",
        "email": "new_admin@test.com",
        "password": "SecurePassword123!",
        "role": "admin"
    }
    response = client.post("/api/v1/admin/users", json=payload)
    assert response.status_code == 201
    data = response.get_json()
    assert data["username"] == "new_admin"
    assert data["role"] == "admin"
    assert data["is_active"] is True

@pytest.mark.e2e
def test_create_admin_user_success_operator(client: FlaskClient, session):
    admin = User(
        username="admin_boss_2",
        first_name="Admin",
        last_name="Boss",
        email="boss2@test.com",
        password_hash=hash_password("password"),
        role=Role.ADMIN,
        is_email_verified=True
    )
    from participium.models.category import Category
    category = Category(name="Roads", is_active=True)
    session.add(admin)
    session.add(category)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "admin_boss_2", "password": "password"})
    
    payload = {
        "username": "new_operator",
        "first_name": "New",
        "last_name": "Operator",
        "email": "new_op@test.com",
        "password": "SecurePassword123!",
        "role": "operator",
        "category_id": category.id
    }
    response = client.post("/api/v1/admin/users", json=payload)
    assert response.status_code == 201
    data = response.get_json()
    assert data["username"] == "new_operator"
    assert data["role"] == "operator"

@pytest.mark.e2e
def test_create_admin_user_persistence_and_login(client: FlaskClient, session):
    admin = User(
        username="admin_boss_3",
        first_name="Admin",
        last_name="Boss",
        email="boss3@test.com",
        password_hash=hash_password("password"),
        role=Role.ADMIN,
        is_email_verified=True
    )
    session.add(admin)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "admin_boss_3", "password": "password"})
    
    # Create new user
    client.post("/api/v1/admin/users", json={
        "username": "login_test_user",
        "first_name": "F", "last_name": "L",
        "email": "login_test@test.com",
        "password": "LoginPass123!",
        "role": "citizen"
    })
    
    # Logout admin
    client.post("/api/v1/auth/logout")
    
    # Login with new user
    response = client.post("/api/v1/auth/login", json={
        "identifier": "login_test_user",
        "password": "LoginPass123!"
    })
    assert response.status_code == 200
    # The response is {"message": "...", "user": UserDTO}
    assert response.get_json()["user"]["username"] == "login_test_user"
    # Note: serialize_user might not include category_id if it follows standard DTOs
    # but the creation logic should be covered.
