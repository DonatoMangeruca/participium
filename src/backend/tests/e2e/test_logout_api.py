from tests.e2e.fixtures import client, application, register_user_for_test_login

def test_logout_api(client):
    user = register_user_for_test_login(client)

    login_response = client.post("/api/v1/auth/login",
        json={
            "identifier": user["username"],
            "password": user["password"],
        },
    )

    assert login_response.status_code == 200

    logout_response = client.post("/api/v1/auth/logout")

    assert logout_response.status_code == 200
    assert logout_response.get_json() == {"message": "Logged out."}