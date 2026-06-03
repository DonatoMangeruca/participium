import pytest
from participium.routes.api import _as_bool
from tests.e2e.fixtures import client, application
from flask import current_app


def test_register_user_api_success(application, client):
    with application.app_context():
        old_value = current_app.config["SETTINGS"].expose_verification_links
        current_app.config["SETTINGS"].expose_verification_links = False

    payload = {
        "username": "rebecca_laurenti",
        "first_name": "Rebecca",
        "last_name": "Laurenti",
        "email": "rebecca.laurenti@gmail.com",
        "password": "password_prova!",
    }

    response = client.post("/api/v1/auth/register", json=payload)

    with application.app_context():
        current_app.config["SETTINGS"].expose_verification_links = old_value

    assert response.status_code == 201

    data = response.get_json()

    assert "user" in data
    assert data["user"]["username"] == payload["username"]
    assert data["user"]["email"] == payload["email"]
    assert data["user"]["first_name"] == payload["first_name"]
    assert data["user"]["last_name"] == payload["last_name"]
    assert "verification_url" not in data


def test_register_user_api_success_with_expose_verification_links(application, client):
    with application.app_context():
        old_value = current_app.config["SETTINGS"].expose_verification_links
        current_app.config["SETTINGS"].expose_verification_links = True

    payload = {
        "username": "rebecca_laurenti_2",
        "first_name": "Rebecca",
        "last_name": "Laurenti",
        "email": "rebecca.laurenti_2@gmail.com",
        "password": "password_prova!",
    }

    response = client.post("/api/v1/auth/register", json=payload)

    with application.app_context():
        current_app.config["SETTINGS"].expose_verification_links = old_value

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
        "email": "rebecca.laurenti.no.username@gmail.com",
        "password": "password_prova!",
    }

    response = client.post("/api/v1/auth/register", json=payload)

    assert response.status_code == 400

    data = response.get_json()

    assert "username" in data["error"]


@pytest.mark.parametrize(
    "value, expected",
    [
        (None, False),
        (True, True),
        (False, False),
        ("1", True),
        ("true", True),
        ("yes", True),
        ("on", True),
        (" TRUE ", True),
        ("Yes", True),
        ("0", False),
        ("false", False),
        ("no", False),
        ("off", False),
        ("", False),
        ("random", False),
        (1, True),
        (0, False),
    ],
)
def test_as_bool(value, expected):
    assert _as_bool(value) is expected


def test_as_bool_none_with_default_true():
    assert _as_bool(None, default=True) is True