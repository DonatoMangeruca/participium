from tests.e2e.fixtures import client, application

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
