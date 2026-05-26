import pytest

from datetime import timedelta
from types import SimpleNamespace
from unittest.mock import Mock, patch
from tests.unit.fixtures import session_mock

from participium.core.utils import utcnow
from participium.core.exceptions import (
    AuthenticationError,
    ValidationError,
)
from participium.models.enums import Role
from participium.models import User, EmailVerificationToken
from participium.repositories.token_repository import TokenRepository
from participium.repositories.user_repository import UserRepository
from participium.services.auth_service import AuthService
from participium.gateways import EmailGateway


@pytest.mark.unit
class TestAuthService:
    USER1 = User(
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

    USER2 = User(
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
    def user_repository(self):
        return Mock(spec=UserRepository)

    @pytest.fixture
    def token_repository(self):
        return Mock(spec=TokenRepository)

    @pytest.fixture
    def email_gateway(self):
        return Mock(spec=EmailGateway)

    @pytest.fixture
    def service(
        self,
        session_mock,
        user_repository,
        token_repository,
        email_gateway,
    ):
        return AuthService(
            session=session_mock,
            user_repository=user_repository,
            token_repository=token_repository,
            email_gateway=email_gateway,
        )

    @pytest.mark.parametrize(
        ["payload", "get_by_username_value", "get_by_email_value", "verification_base_url", "expected_exception"],
        [
            [
                {
                    "username": " rebecca ",
                    "first_name": " Rebecca ",
                    "last_name": " Laurenti ",
                    "email": "REBECCA@TEST.COM ",
                    "password": "secret",
                },
                None, None,
                None, None
            ],
            [
                {
                    "username": " rebecca ",
                    "first_name": " Rebecca ",
                    "last_name": " Laurenti ",
                    "email": "REBECCA@TEST.COM ",
                    "password": "secret",
                },
                None, None,
                "https://example.com/verify/", None
            ],
            [
                {
                    "username": "",
                    "first_name": "Rebecca",
                    "last_name": "Laurenti",
                    "email": "rebecca@test.com",
                    "password": "secret",
                },
                None, None,
                None, ValidationError
            ],
            [
                {
                    "username": "rebecca",
                    "first_name": "Rebecca",
                    "last_name": "Laurenti",
                    "email": "rebecca@test.com",
                    "password": "secret",
                },
                None, USER1,
                None, ValidationError
            ],
            [
                {
                    "username": "rebecca",
                    "first_name": "Rebecca",
                    "last_name": "Laurenti",
                    "email": "rebecca@test.com",
                    "password": "secret",
                },
                USER1, None,
                None, ValidationError
            ],
        ]
    )
    def test_register_user(
        self,
        service,
        user_repository,
        email_gateway,
        payload,
        get_by_username_value,
        get_by_email_value,
        verification_base_url,
        expected_exception
    ):
        user_repository.get_by_username.return_value = get_by_username_value
        user_repository.get_by_email.return_value = get_by_email_value

        if expected_exception:
            with pytest.raises(expected_exception):
                service.register_user(payload, verification_base_url=verification_base_url)
        else:
            user, verification_url = service.register_user(payload, verification_base_url=verification_base_url)
            if verification_base_url:
                email_gateway.send.assert_called_once_with(
                    recipient=user.email,
                    subject="Verify your Participium account",
                    body="Open this link to verify your account: " + verification_url,
                )
            assert user.username == payload["username"].strip()
            assert user.first_name == payload["first_name"].strip()
            assert user.last_name == payload["last_name"].strip()
            assert user.email == payload["email"].lower().strip()
            assert user.role == Role.CITIZEN

    @pytest.mark.parametrize(
        ["user", "token", "token_str", "expected_exception"],
        [
            [
                USER1,
                EmailVerificationToken(
                    user_id=1,
                    token="verification-token",
                    expires_at=utcnow() + timedelta(hours=1),
                    is_used=False,
                ),
                "verification-token", None
            ],
            [
                USER1,
                None,
                "verification-token", ValidationError
            ],
            [
                USER1,
                EmailVerificationToken(
                    user_id=1,
                    token="verification-token",
                    expires_at=utcnow() + timedelta(hours=1),
                    is_used=True
                ),
                "verification-token", ValidationError
            ],
            [
                USER1,
                EmailVerificationToken(
                    user_id=1,
                    token="verification-token",
                    expires_at=utcnow() - timedelta(hours=1),
                    is_used=False
                ),
                "verification-token", ValidationError
            ],
        ]
    )
    def test_verify_email(
        self, service, token_repository,
        user, token, token_str, expected_exception
    ):
        if token: token.user = user
        token_repository.get_by_token.return_value = token

        if expected_exception:
            with pytest.raises(expected_exception):
                service.verify_email(token_str)
        else:
            res = service.verify_email(token_str)
            assert res is user
            assert token.is_used
            assert user.is_email_verified

    @pytest.mark.parametrize(
        ["user", "identifier", "password", "verify_email", "expected_exception"],
        [
            [USER1, " rebecca  ", "secret", True, None],
            [None, "unknown", "secret", True, AuthenticationError],
            [
                User(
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
                ),
                "rebecca", "secret", True, AuthenticationError
            ],
            [USER1, "rebecca", "wrong_password", False, AuthenticationError],
            [
                User(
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
                ),
                "invalid_identifier", "secret", True, AuthenticationError
            ]
        ]
    )
    def test_authenticate(
        self, service, user_repository,
        user, identifier, password, verify_email, expected_exception
    ):
        user_repository.get_by_username_or_email.return_value = user

        with patch("participium.services.auth_service.verify_password", return_value=verify_email):
            if expected_exception:
                with pytest.raises(expected_exception):
                    service.authenticate(identifier=identifier, password=password)
            else:
                res = service.authenticate(identifier=identifier, password=password)
                assert res is user