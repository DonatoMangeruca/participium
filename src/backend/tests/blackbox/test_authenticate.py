from __future__ import annotations

import pytest
from unittest.mock import Mock

from participium.core.exceptions import AuthenticationError
from participium.core.security import hash_password
from participium.models.user import User
from participium.services.auth_service import AuthService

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
    password_hash=hash_password(VALID_PASSWORD),
    is_active=True,
    is_email_verified=True,
)
VALID_EMAIL_USER = User(
    id=2,
    username="mario.rossi",
    first_name="Mario",
    last_name="Rossi",
    email=VALID_EMAIL,
    password_hash=hash_password(VALID_PASSWORD),
    is_active=True,
    is_email_verified=True,
)
INACTIVE_USER = User(
    id=3,
    username=VALID_USERNAME,
    first_name="Mario",
    last_name="Rossi",
    email=VALID_EMAIL,
    password_hash=hash_password(VALID_PASSWORD),
    is_active=False,
    is_email_verified=True,
)
UNVERIFIED_USER = User(
    id=4,
    username=VALID_USERNAME,
    first_name="Mario",
    last_name="Rossi",
    email=VALID_EMAIL,
    password_hash=hash_password(VALID_PASSWORD),
    is_active=True,
    is_email_verified=False,
)


@pytest.fixture
def user_repository():
    return Mock()


@pytest.fixture
def auth_service(user_repository):
    session = Mock()
    token_repository = Mock()
    email_gateway = Mock()
    return AuthService(session, user_repository, token_repository, email_gateway)

@pytest.mark.parametrize(
    ("identifier", "password", "expected"),
    (
        (VALID_USERNAME, VALID_PASSWORD, VALID_USERNAME_USER),
        (VALID_EMAIL, VALID_PASSWORD, VALID_EMAIL_USER)
    )
)
def test_authenticate_success(auth_service, user_repository, identifier, password, expected):
    user_repository.get_by_username_or_email.return_value = expected
    user = auth_service.authenticate(identifier, password)
    assert user == expected

@pytest.mark.parametrize(
    ("identifier", "password"),
    (
        (VALID_USERNAME, INVALID_PASSWORD),
        (VALID_EMAIL, INVALID_PASSWORD),
        (INVALID_USERNAME, "password"),
        (INVALID_EMAIL, "password"),
    )
)
def test_authenticate_error(auth_service, user_repository, identifier, password):
    if identifier in {VALID_USERNAME, VALID_EMAIL}:
        user_repository.get_by_username_or_email.return_value = VALID_EMAIL_USER
    else:
        user_repository.get_by_username_or_email.return_value = None
    with pytest.raises(AuthenticationError):
        auth_service.authenticate(identifier, password)

@pytest.mark.parametrize(
    ("identifier", "password"),
    (
        (VALID_USERNAME, VALID_PASSWORD),
    )
)
def test_authenticate_inactive(auth_service, user_repository, identifier, password):
    user_repository.get_by_username_or_email.return_value = INACTIVE_USER
    with pytest.raises(AuthenticationError):
        auth_service.authenticate(identifier, password)

@pytest.mark.parametrize(
    ("identifier", "password"),
    (
        (VALID_USERNAME, VALID_PASSWORD),
    )
)
def test_authenticate_unverified(auth_service, user_repository, identifier, password):
    user_repository.get_by_username_or_email.return_value = UNVERIFIED_USER
    with pytest.raises(AuthenticationError):
        auth_service.authenticate(identifier, password)

@pytest.mark.parametrize(
    ("identifier", "password"),
    (
        (None, VALID_PASSWORD),
        (VALID_USERNAME, None),
        ("", VALID_PASSWORD),
        (VALID_USERNAME, "")
    )
)
def test_authenticate_boundary(auth_service, identifier, password):
    with pytest.raises(Exception):
        auth_service.authenticate(identifier, password)