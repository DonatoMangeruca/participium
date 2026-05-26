from __future__ import annotations
import pytest
from flask.testing import FlaskClient
from participium.models.user import User
from participium.models.category import Category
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

@pytest.mark.e2e
def test_admin_categories_success(client: FlaskClient, session):
    admin = User(
        username="admin_viewer",
        first_name="Admin",
        last_name="Viewer",
        email="admin_viewer@test.com",
        password_hash=hash_password("password"),
        role=Role.ADMIN,
        is_email_verified=True
    )
    cat_active = Category(name="Active Cat", is_active=True)
    cat_inactive = Category(name="Inactive Cat", is_active=False)
    session.add(admin)
    session.add(cat_active)
    session.add(cat_inactive)
    session.commit()

    client.post("/api/v1/auth/login", json={"identifier": "admin_viewer", "password": "password"})
    
    response = client.get("/api/v1/admin/categories")
    assert response.status_code == 200
    data = response.get_json()
    
    names = [c["name"] for c in data]
    assert "Active Cat" in names
    assert "Inactive Cat" in names
    
    # Also verify that the regular public API only shows active ones
    public_response = client.get("/api/v1/categories")
    assert public_response.status_code == 200
    public_names = [c["name"] for c in public_response.get_json()]
    assert "Active Cat" in public_names
    assert "Inactive Cat" not in public_names
