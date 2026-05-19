from tests.e2e.fixtures import client, application

def register_user_for_test_login(client):
    payload = {
        "username": "rebecca_laurenti",
        "first_name" : "Rebecca", 
        "last_name": "Laurenti",
        "email": "rebecca.laurenti@gmail.com",
        "password": "password_prova",
    }

    response = client.post("/api/v1/auth/register", json=payload)
    assert response.status_code == 201

    verification_url = response.get_json()["verification_url"]
    verify_path = verification_url.replace("http://localhost", "")

    verify_response = client.get(verify_path)
    assert verify_response.status_code == 200

    return payload



def test_login_api_success_with_username(client):
    user = register_user_for_test_login(client)

    response = client.post("/api/v1/auth/login",
        json={
            "identifier": user["username"],
            "password": user["password"],
        },
    )

    assert response.status_code == 200

    data = response.get_json()
    assert data["message"] == "Logged in."
    assert data["user"]["username"] == user["username"]
    assert data["user"]["email"] == user["email"]


def test_login_api_success_with_email(client):
    user = register_user_for_test_login(client)

    response = client.post("/api/v1/auth/login",
        json={
            "identifier": user["email"],
            "password": user["password"],
        },
    )

    assert response.status_code == 200

    data = response.get_json()
    assert data["message"] == "Logged in."
    assert data["user"]["username"] == user["username"]
    assert data["user"]["email"] == user["email"]


def test_login_api_wrong_password(client):
    user = register_user_for_test_login(client)

    response = client.post("/api/v1/auth/login",
        json={
            "identifier": user["username"],
            "password": "wrong_password",
        },
    )

    assert response.status_code == 401

    data = response.get_json()
    assert "error" in data


def test_login_api_unknown_user(client):
    response = client.post("/api/v1/auth/login",
        json={
            "identifier": "unknown_user",
            "password": "password_prova",
        },
    )

    assert response.status_code == 401

    data = response.get_json()
    assert "error" in data
    

def test_login_api_missing_identifier(client):
    response = client.post(
        "/api/v1/auth/login",
        json={
            "password": "password_prova",
        },
    )

    assert response.status_code == 401
    

def test_login_api_missing_password(client):
    response = client.post(
        "/api/v1/auth/login",
        json={
            "identifier": "rebecca_laurenti",
        },
    )

    assert response.status_code == 401


def test_login_api_empty_payload(client):
    response = client.post("/api/v1/auth/login", json={})

    assert response.status_code == 401