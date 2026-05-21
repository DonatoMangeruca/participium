from tests.e2e.fixtures import client, application
from flask import current_app

def test_register_user_api_success(client):
    payload = {
        "username": "rebecca_laurenti",
        "first_name": "Rebecca",
        "last_name": "Laurenti",
        "email": "rebecca.laurenti@gmail.com",
        "password": "password_prova!",
    }

    response = client.post("/api/v1/auth/register", json=payload)

    assert response.status_code == 201

    data = response.get_json()

    assert "user" in data
    assert data["user"]["username"] == payload["username"]
    assert data["user"]["email"] == payload["email"]
    assert data["user"]["first_name"] == payload["first_name"]
    assert data["user"]["last_name"] == payload["last_name"]

def test_register_user_api_success_with_expose_verification_links(application, client):
    with application.app_context():
        current_app.config["SETTINGS"].expose_verification_links = True
    
        payload = {
            "username": "rebecca_laurenti",
            "first_name": "Rebecca",
            "last_name": "Laurenti",
            "email": "rebecca.laurenti@gmail.com",
            "password": "password_prova!",
        }

        response = client.post("/api/v1/auth/register", json=payload)

        assert response.status_code == 201

        data = response.get_json()

        assert "user" in data
        assert data["user"]["username"] == payload["username"]
        assert data["user"]["email"] == payload["email"]
        assert data["user"]["first_name"] == payload["first_name"]
        assert data["user"]["last_name"] == payload["last_name"]
        assert "verification_url" in data


def test_register_user_api_validation_error_missing_username(client):
    payload = {
        "first_name": "Rebecca",
        "last_name": "Laurenti",
        "email": "rebecca.laurenti@gmail.com",
        "password": "password_prova!",
    }

    response = client.post("/api/v1/auth/register", json=payload)

    assert response.status_code == 400

    data = response.get_json()
    assert "username" in data["error"]
