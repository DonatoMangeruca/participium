from __future__ import annotations
import pytest
from flask.testing import FlaskClient
from participium.models.user import User
from participium.models.enums import Role
from participium.models.category import Category
from participium.core.security import hash_password
from tests.e2e.fixtures import application, session, client

@pytest.mark.e2e
def test_update_category_unauthorized(client: FlaskClient):
    response = client.put("/api/v1/admin/categories/1", json={"name": "New Name"})
    assert response.status_code == 401

@pytest.mark.e2e
def test_update_category_forbidden_for_citizen(client: FlaskClient, session):
    citizen = User(
        username="citizen_test",
        first_name="Citizen",
        last_name="Test",
        email="citizen@test.com",
        password_hash=hash_password("password"),
        role=Role.CITIZEN,
        is_email_verified=True
    )
    session.add(citizen)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "citizen_test", "password": "password"})
    
    response = client.put("/api/v1/admin/categories/1", json={"name": "New Name"})
    assert response.status_code == 403

@pytest.mark.e2e
def test_update_category_success(client: FlaskClient, session):
    admin = User(
        username="admin_test",
        first_name="Admin",
        last_name="Test",
        email="admin@test.com",
        password_hash=hash_password("password"),
        role=Role.ADMIN,
        is_email_verified=True
    )
    category = Category(name="Old Category", is_active=True)
    session.add(admin)
    session.add(category)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "admin_test", "password": "password"})
    
    response = client.put(f"/api/v1/admin/categories/{category.id}", json={
        "name": "Updated Category",
        "is_active": "false"
    })
    
    assert response.status_code == 200
    data = response.get_json()
    assert data["name"] == "Updated Category"
    assert data["is_active"] is False
