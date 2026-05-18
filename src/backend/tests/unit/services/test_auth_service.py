import pytest
from datetime import timedelta
from types import SimpleNamespace
from unittest.mock import Mock, patch

from participium.core.exceptions import AuthenticationError, ValidationError
from participium.core.utils import utcnow
from participium.models.enums import Role
from participium.repositories.token_repository import TokenRepository
from participium.repositories.user_repository import UserRepository
from participium.services.auth_service import AuthService
from participium.services.email_service import BaseEmailGateway


def make_user(
    id,
    username,
    first_name,
    last_name,
    email,
    password_hash,
    role,
    category_id,
    is_active,
    is_email_verified,
    email_notifications_enabled,
    profile_picture_path,
):
    return SimpleNamespace(
        id=id,
        username=username,
        first_name=first_name,
        last_name=last_name,
        email=email,
        password_hash=password_hash,
        role=role,
        category_id=category_id,
        is_active=is_active,
        is_email_verified=is_email_verified,
        email_notifications_enabled=email_notifications_enabled,
        profile_picture_path=profile_picture_path,
    )


def make_token(
    user_id,
    token,
    expires_at,
    is_used,
    user,
):
    return SimpleNamespace(
        user_id=user_id,
        token=token,
        expires_at=expires_at,
        is_used=is_used,
        user=user,
    )


DEFAULT_USER_1 = make_user(
    id=1,
    username="rebecca",
    first_name="Rebecca",
    last_name="Laurenti",
    email="rebecca@test.com",
    password_hash="hashed-password",
    role=Role.CITIZEN,
    category_id=None,
    is_active=True,
    is_email_verified=True,
    email_notifications_enabled=True,
    profile_picture_path=None,
)

DEFAULT_USER_2 = make_user(
    id=2,
    username="laura",
    first_name="Laura",
    last_name="Rossi",
    email="laura@test.com",
    password_hash="hashed-password",
    role=Role.CITIZEN,
    category_id=None,
    is_active=True,
    is_email_verified=True,
    email_notifications_enabled=True,
    profile_picture_path=None,
)


@pytest.fixture
def session():
    return Mock()


@pytest.fixture
def user_repository():
    return Mock(spec=UserRepository)


@pytest.fixture
def token_repository():
    return Mock(spec=TokenRepository)


@pytest.fixture
def email_gateway():
    return Mock(spec=BaseEmailGateway)


@pytest.fixture
def service(
    session,
    user_repository,
    token_repository,
    email_gateway,
):
    return AuthService(
        session=session,
        user_repository=user_repository,
        token_repository=token_repository,
        email_gateway=email_gateway,
    )



def test_register_user_creates_user_without_verification_url(
    service,
    user_repository,
):
    payload = {
        "username": " rebecca ",
        "first_name": " Rebecca ",
        "last_name": " Laurenti ",
        "email": "REBECCA@TEST.COM ",
        "password": "secret",
    }

    user_repository.get_by_username.return_value = None
    user_repository.get_by_email.return_value = None

    user, verification_url = service.register_user(payload)

    assert user.username == "rebecca"
    assert user.first_name == "Rebecca"
    assert user.last_name == "Laurenti"
    assert user.email == "rebecca@test.com"
    assert user.role == Role.CITIZEN
    assert user.is_active is True
    assert user.is_email_verified is False
    assert user.email_notifications_enabled is True
    assert verification_url is None


def test_register_user_creates_verification_url_and_sends_email(
    service,
    user_repository,
    email_gateway,
):
    payload = {
        "username": " rebecca ",
        "first_name": " Rebecca ",
        "last_name": " Laurenti ",
        "email": "REBECCA@TEST.COM ",
        "password": "secret",
    }

    user_repository.get_by_username.return_value = None
    user_repository.get_by_email.return_value = None

    with patch(
        "participium.services.auth_service.generate_token",
        return_value="verification-token",
    ):
        user, verification_url = service.register_user(
            payload=payload,
            verification_base_url="https://example.com/verify/",
        )

    assert user.email == "rebecca@test.com"
    assert verification_url == "https://example.com/verify/verification-token"

    email_gateway.send.assert_called_once_with(
        recipient="rebecca@test.com",
        subject="Verify your Participium account",
        body="Open this link to verify your account: https://example.com/verify/verification-token",
    )


def test_register_user_raises_if_required_field_is_missing(service):
    payload = {
        "username": "",
        "first_name": "Rebecca",
        "last_name": "Laurenti",
        "email": "rebecca@test.com",
        "password": "secret",
    }

    with pytest.raises(ValidationError, match="Missing required fields: username"):
        service.register_user(payload)


def test_register_user_raises_if_username_already_exists(
    service,
    user_repository,
):
    payload = {
        "username": "rebecca",
        "first_name": "Rebecca",
        "last_name": "Laurenti",
        "email": "rebecca@test.com",
        "password": "secret",
    }

    user_repository.get_by_username.return_value = DEFAULT_USER_1

    with pytest.raises(ValidationError, match="Username already in use"):
        service.register_user(payload)


def test_register_user_raises_if_email_already_exists(
    service,
    user_repository,
):
    payload = {
        "username": "rebecca",
        "first_name": "Rebecca",
        "last_name": "Laurenti",
        "email": "rebecca@test.com",
        "password": "secret",
    }

    user_repository.get_by_username.return_value = None
    user_repository.get_by_email.return_value = DEFAULT_USER_1

    with pytest.raises(ValidationError, match="Email already in use"):
        service.register_user(payload)


def test_verify_email_marks_token_used_and_user_verified(
    service,
    token_repository,
):
    user = make_user(
        id=1,
        username="rebecca",
        first_name="Rebecca",
        last_name="Laurenti",
        email="rebecca@test.com",
        password_hash="hashed-password",
        role=Role.CITIZEN,
        category_id=None,
        is_active=True,
        is_email_verified=False,
        email_notifications_enabled=True,
        profile_picture_path=None,
    )

    token = make_token(
        user_id=1,
        token="verification-token",
        expires_at=utcnow() + timedelta(hours=1),
        is_used=False,
        user=user,
    )

    token_repository.get_by_token.return_value = token

    result = service.verify_email("verification-token")

    assert result is user
    assert token.is_used is True
    assert user.is_email_verified is True


def test_verify_email_raises_if_token_does_not_exist(
    service,
    token_repository,
):
    token_repository.get_by_token.return_value = None

    with pytest.raises(ValidationError, match="Verification token is invalid"):
        service.verify_email("invalid-token")


def test_verify_email_raises_if_token_is_already_used(
    service,
    token_repository,
):
    token = make_token(
        user_id=1,
        token="verification-token",
        expires_at=utcnow() + timedelta(hours=1),
        is_used=True,
        user=DEFAULT_USER_1,
    )

    token_repository.get_by_token.return_value = token

    with pytest.raises(ValidationError, match="Verification token is invalid"):
        service.verify_email("verification-token")


def test_verify_email_raises_if_token_is_expired(
    service,
    token_repository,
):
    token = make_token(
        user_id=1,
        token="verification-token",
        expires_at=utcnow() - timedelta(hours=1),
        is_used=False,
        user=DEFAULT_USER_1,
    )

    token_repository.get_by_token.return_value = token

    with pytest.raises(ValidationError, match="Verification token has expired"):
        service.verify_email("verification-token")


def test_authenticate_returns_user_with_valid_credentials(
    service,
    user_repository,
):
    user_repository.get_by_username_or_email.return_value = DEFAULT_USER_1

    with patch(
        "participium.services.auth_service.verify_password",
        return_value=True,
    ):
        result = service.authenticate(
            identifier=" rebecca ",
            password="secret",
        )

    assert result is DEFAULT_USER_1


def test_authenticate_raises_if_user_does_not_exist(
    service,
    user_repository,
):
    user_repository.get_by_username_or_email.return_value = None

    with pytest.raises(AuthenticationError, match="Invalid credentials"):
        service.authenticate(
            identifier="unknown",
            password="secret",
        )


def test_authenticate_raises_if_user_is_inactive(
    service,
    user_repository,
):
    inactive_user = make_user(
        id=1,
        username="rebecca",
        first_name="Rebecca",
        last_name="Laurenti",
        email="rebecca@test.com",
        password_hash="hashed-password",
        role=Role.CITIZEN,
        category_id=None,
        is_active=False,
        is_email_verified=True,
        email_notifications_enabled=True,
        profile_picture_path=None,
    )

    user_repository.get_by_username_or_email.return_value = inactive_user

    with pytest.raises(AuthenticationError, match="Invalid credentials"):
        service.authenticate(
            identifier="rebecca",
            password="secret",
        )


def test_authenticate_raises_if_password_is_invalid(
    service,
    user_repository,
):
    user_repository.get_by_username_or_email.return_value = DEFAULT_USER_1

    with patch(
        "participium.services.auth_service.verify_password",
        return_value=False,
    ):
        with pytest.raises(AuthenticationError, match="Invalid credentials"):
            service.authenticate(
                identifier="rebecca",
                password="wrong-password",
            )


def test_authenticate_raises_if_email_is_not_verified(
    service,
    user_repository,
):
    unverified_user = make_user(
        id=1,
        username="rebecca",
        first_name="Rebecca",
        last_name="Laurenti",
        email="rebecca@test.com",
        password_hash="hashed-password",
        role=Role.CITIZEN,
        category_id=None,
        is_active=True,
        is_email_verified=False,
        email_notifications_enabled=True,
        profile_picture_path=None,
    )

    user_repository.get_by_username_or_email.return_value = unverified_user

    with patch(
        "participium.services.auth_service.verify_password",
        return_value=True,
    ):
        with pytest.raises(
            AuthenticationError,
            match="Email verification is required before login",
        ):
            service.authenticate(
                identifier="rebecca",
                password="secret",
            )