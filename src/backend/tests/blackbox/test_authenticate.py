from __future__ import annotations


import pytest
from participium.services.auth_service import AuthService
from participium.models.user import User
from participium.core.exceptions import AuthenticationError

VALID_USERNAME = "valid_username"
INVALID_USERNAME = "invalid_username"
VALID_EMAIL = "valid@test.com"
INVALID_EMAIL = "invalid@test.com"
VALID_PASSWORD = "validpassword"
INVALID_PASSWORD = "invalidpassword"

VALID_USERNAME_USER = User(
    id=1,
    username=VALID_USERNAME,
    first_name="Mario",
    last_name="Rossi",
    email="mario.rossi@example.com",
    password_hash=VALID_PASSWORD,
    is_active=True,
    is_email_verified=True,
)
VALID_EMAIL_USER = User(
    id=2,
    username="mario.rossi",
    first_name="Mario",
    last_name="Rossi",
    email=VALID_EMAIL,
    password_hash=VALID_PASSWORD,
    is_active=True,
    is_email_verified=True,
)
INACTIVE_USER = User(
    id=3,
    username=VALID_USERNAME,
    first_name="Mario",
    last_name="Rossi",
    email=VALID_EMAIL,
    password_hash=VALID_PASSWORD,
    is_active=False,
    is_email_verified=True,
)
UNVERIFIED_USER = User(
    id=4,
    username=VALID_USERNAME,
    first_name="Mario",
    last_name="Rossi",
    email=VALID_EMAIL,
    password_hash=VALID_PASSWORD,
    is_active=True,
    is_email_verified=False,
)

@pytest.mark.skip(reason="Disabled.")
@pytest.mark.parametrize(
    ("identifier", "password", "expected"),
    (
        (VALID_USERNAME, VALID_PASSWORD, VALID_USERNAME_USER),
        (VALID_EMAIL, VALID_PASSWORD, VALID_EMAIL_USER)
    )
)
def test_authenticate_success(identifier, password, expected):
    auth_service = AuthService()
    user = auth_service.authenticate(identifier, password)
    assert user == expected

@pytest.mark.skip(reason="Disabled.")
@pytest.mark.parametrize(
    ("identifier", "password"),
    (
        (VALID_USERNAME, INVALID_PASSWORD),
        (VALID_EMAIL, INVALID_PASSWORD),
        (INVALID_USERNAME, "password"),
        (INVALID_EMAIL, "password"),
    )
)
def test_authenticate_error(identifier, password):
    auth_service = AuthService()
    with pytest.raises(AuthenticationError):
        auth_service.authenticate(identifier, password)

@pytest.mark.skip(reason="Disabled.")
@pytest.mark.parametrize(
    ("identifier", "password"),
    (
        (VALID_USERNAME, VALID_PASSWORD),
    )
)
def test_authenticate_inactive(identifier, password):
    auth_service = AuthService()
    with pytest.raises(AuthenticationError):
        auth_service.authenticate(identifier, password)

@pytest.mark.skip(reason="Disabled.")
@pytest.mark.parametrize(
    ("identifier", "password"),
    (
        (VALID_USERNAME, VALID_PASSWORD),
    )
)
def test_authenticate_unverified(identifier, password):
    auth_service = AuthService()
    with pytest.raises(AuthenticationError):
        auth_service.authenticate(identifier, password)

@pytest.mark.skip(reason="Disabled.")
@pytest.mark.parametrize(
    ("identifier", "password"),
    (
        (None, VALID_PASSWORD),
        (VALID_USERNAME, None),
        ("", VALID_PASSWORD),
        (VALID_USERNAME, "")
    )
)
def test_authenticate_boundary(identifier, password):
    auth_service = AuthService()
    with pytest.raises(AuthenticationError):
        auth_service.authenticate(identifier, password)