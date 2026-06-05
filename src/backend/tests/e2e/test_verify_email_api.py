from tests.e2e.fixtures import client, application


def test_verify_email_api_success(client):
    register_payload = {
        "username": "rebecca_laurenti",
        "first_name": "Rebecca",
        "last_name": "Laurenti",
        "email": "rebecca.laurenti@gmail.com",
        "password": "password_prova",
    }

    register_response = client.post(
        "/api/v1/auth/register",
        json=register_payload,
    )

    assert register_response.status_code == 201

    register_data = register_response.get_json()

    verification_url = register_data["verification_url"]

    verify_path = verification_url.replace("http://localhost", "")

    response = client.get(verify_path)

    assert response.status_code == 200

    data = response.get_json()

    assert data["message"] == "Email verified."
    assert data["user"]["email"] == register_payload["email"]
    assert data["user"]["is_email_verified"] is True


def test_verify_email_api_invalid_token(client):
    response = client.get("/api/v1/auth/verify/invalid-token")

    assert response.status_code == 400

    data = response.get_json()

    assert "error" in data



def test_verify_email_api_token_already_used(client):
    register_payload = {
        "username": "rebecca_laurenti",
        "first_name": "Rebecca",
        "last_name": "Laurenti",
        "email": "rebecca.laurenti@gmail.com",
        "password": "password_prova",
    }

    register_response = client.post(
        "/api/v1/auth/register",
        json=register_payload,
    )

    assert register_response.status_code == 201

    verification_url = register_response.get_json()["verification_url"]
    verify_path = verification_url.replace("http://localhost", "")

    first_response = client.get(verify_path)
    assert first_response.status_code == 200

    second_response = client.get(verify_path)
    assert second_response.status_code == 400

    data = second_response.get_json()
    assert "error" in data