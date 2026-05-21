from __future__ import annotations
import pytest
from flask.testing import FlaskClient
from participium.models.user import User
from participium.models.category import Category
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

@pytest.mark.e2e
def test_create_category_success(client: FlaskClient, session):
    admin = User(
        username="admin_creator",
        first_name="Admin",
        last_name="Creator",
        email="admin_creator@test.com",
        password_hash=hash_password("password"),
        role=Role.ADMIN,
        is_email_verified=True
    )
    session.add(admin)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "admin_creator", "password": "password"})
    
    response = client.post("/api/v1/admin/categories", json={"name": "New Category Success"})
    assert response.status_code == 201
    data = response.get_json()
    assert data["name"] == "New Category Success"
    assert data["is_active"] is True

@pytest.mark.e2e
def test_create_category_validation_empty(client: FlaskClient, session):
    admin = User(
        username="admin_creator_2",
        first_name="Admin",
        last_name="Creator",
        email="admin2@test.com",
        password_hash=hash_password("password"),
        role=Role.ADMIN,
        is_email_verified=True
    )
    session.add(admin)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "admin_creator_2", "password": "password"})
    
    # Empty name (after strip)
    response = client.post("/api/v1/admin/categories", json={"name": "   "})
    assert response.status_code == 400
    assert "required" in response.get_json()["error"]

@pytest.mark.e2e
def test_create_category_validation_duplicate(client: FlaskClient, session):
    admin = User(
        username="admin_creator_3",
        first_name="Admin",
        last_name="Creator",
        email="admin3@test.com",
        password_hash=hash_password("password"),
        role=Role.ADMIN,
        is_email_verified=True
    )
    cat = Category(name="Existing Cat", is_active=True)
    session.add(admin)
    session.add(cat)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "admin_creator_3", "password": "password"})
    
    response = client.post("/api/v1/admin/categories", json={"name": "Existing Cat"})
    assert response.status_code == 400
    assert "already exists" in response.get_json()["error"]

@pytest.mark.e2e
def test_create_category_persistence(client: FlaskClient, session):
    admin = User(
        username="admin_creator_4",
        first_name="Admin",
        last_name="Creator",
        email="admin4@test.com",
        password_hash=hash_password("password"),
        role=Role.ADMIN,
        is_email_verified=True
    )
    session.add(admin)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "admin_creator_4", "password": "password"})
    
    # Create
    client.post("/api/v1/admin/categories", json={"name": "Persistent Category"})
    
    # Verify persistence via list API
    response = client.get("/api/v1/categories")
    assert response.status_code == 200
    names = [c["name"] for c in response.get_json()]
    assert "Persistent Category" in names
