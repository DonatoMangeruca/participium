import pytest

from participium import create_app
from participium.database import get_session, close_connection

@pytest.fixture
def application(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite+pysqlite:///:memory:")
    monkeypatch.setenv("AUTO_INIT_DB","true")
    monkeypatch.setenv("BOOTSTRAP_REFERENCE_DATA", "false")
    monkeypatch.setenv("BOOTSTRAP_DEMO_DATA", "false")

    application = create_app()
    application.config.update(TESTING=True)
    return application

@pytest.fixture
def session(application):
    with application.app_context():
        try: yield get_session()
        finally: close_connection()

@pytest.fixture
def client(application):
    return application.test_client()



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