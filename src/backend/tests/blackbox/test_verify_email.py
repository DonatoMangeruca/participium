from __future__ import annotations

import pytest
from datetime import timedelta
from unittest.mock import Mock

from participium.core.exceptions import ValidationError
from participium.core.utils import utcnow
from participium.models.token import EmailVerificationToken
from participium.models.user import User
from participium.services.auth_service import AuthService


VALID_TOKEN = "VALID_TOKEN_FOR_MARIA_ROSSI"
INVALID_TOKEN = "INVALID_TOKEN"
EXPIRED_TOKEN = "EXPIRED_TOKEN_FOR_GIULIA_NERI"
USED_TOKEN = "USED_TOKEN_FOR_LUCA_BIANCHI"

PENDING_VERIFICATION_USER = User(
    id=101,
    username="maria.rossi",
    first_name="Maria",
    last_name="Rossi",
    email="maria.rossi@example.com",
    password_hash="HASHED_PASSWORD_101",
    is_active=True,
    is_email_verified=False,
)

USED_TOKEN_USER = User(
    id=102,
    username="luca.bianchi",
    first_name="Luca",
    last_name="Bianchi",
    email="luca.bianchi@example.com",
    password_hash="HASHED_PASSWORD_102",
    is_active=True,
    is_email_verified=True,
)

EXPIRED_TOKEN_USER = User(
    id=103,
    username="giulia.neri",
    first_name="Giulia",
    last_name="Neri",
    email="giulia.neri@example.com",
    password_hash="HASHED_PASSWORD_103",
    is_active=True,
    is_email_verified=False,
)


@pytest.fixture
def token_repository():
    valid_token = EmailVerificationToken(
        user_id=PENDING_VERIFICATION_USER.id,
        token=VALID_TOKEN,
        expires_at=utcnow() + timedelta(hours=1),
        is_used=False,
    )
    valid_token.user = PENDING_VERIFICATION_USER

    used_token = EmailVerificationToken(
        user_id=USED_TOKEN_USER.id,
        token=USED_TOKEN,
        expires_at=utcnow() + timedelta(hours=1),
        is_used=True,
    )
    used_token.user = USED_TOKEN_USER

    expired_token = EmailVerificationToken(
        user_id=EXPIRED_TOKEN_USER.id,
        token=EXPIRED_TOKEN,
        expires_at=utcnow() - timedelta(hours=1),
        is_used=False,
    )
    expired_token.user = EXPIRED_TOKEN_USER

    token_repo = Mock()
    token_repo.get_by_token.side_effect = lambda value: {
        VALID_TOKEN: valid_token,
        USED_TOKEN: used_token,
        EXPIRED_TOKEN: expired_token,
    }.get(value)
    return token_repo


@pytest.fixture
def auth_service(token_repository):
    session = Mock()
    user_repository = Mock()
    email_gateway = Mock()
    return AuthService(session, user_repository, token_repository, email_gateway)


def test_verify_email_success(auth_service) -> None:
    token_value = VALID_TOKEN

    verified_user = auth_service.verify_email(token_value)

    assert isinstance(verified_user, User)
    assert verified_user.id == PENDING_VERIFICATION_USER.id
    assert verified_user.username == PENDING_VERIFICATION_USER.username
    assert verified_user.first_name == PENDING_VERIFICATION_USER.first_name
    assert verified_user.last_name == PENDING_VERIFICATION_USER.last_name
    assert verified_user.email == PENDING_VERIFICATION_USER.email
    assert verified_user.is_email_verified is True


def test_verify_email_invalid_token(auth_service) -> None:
    token_value = INVALID_TOKEN

    with pytest.raises(ValidationError):
        auth_service.verify_email(token_value)


def test_verify_email_expired_token(auth_service) -> None:
    token_value = EXPIRED_TOKEN

    with pytest.raises(ValidationError):
        auth_service.verify_email(token_value)


def test_verify_email_used_token(auth_service) -> None:
    token_value = USED_TOKEN

    with pytest.raises(ValidationError):
        auth_service.verify_email(token_value)
