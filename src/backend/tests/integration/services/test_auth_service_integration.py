import pytest
from datetime import datetime, timedelta
from tests.integration.fixtures import session, TestData
from sqlalchemy import select

from participium.core.exceptions import ValidationError, AuthenticationError
from participium.core.utils import utcnow
from participium.core.security import hash_password, verify_password
from participium.models import User, EmailVerificationToken

from participium.repositories import UserRepository, TokenRepository
from participium.gateways import EmailGateway
from participium.services import AuthService

@pytest.mark.integration
class TestAuthService:
    @pytest.fixture
    def user_repository(self, session):
        return UserRepository(session)
    @pytest.fixture
    def token_repository(self, session):
        return TokenRepository(session)
    @pytest.fixture
    def email_gateway(self):
        return EmailGateway()
    
    @pytest.fixture
    def service(self, session, user_repository, token_repository, email_gateway):
        return AuthService(session, user_repository, token_repository, email_gateway)
    
    TEST_REGISTER_USER_DATA = TestData({
        "user1": (User, {
            "username": "username1",
            "email": "user1@mail.com",
            "first_name": "first_name1",
            "last_name": "last_name1",
            "password_hash": "pass_hash1"
        })
    })
    TEST_BASE_URL = "https://email_url.com"
    
    @pytest.mark.implementation_bug(
        reason="EmailGateway.send is called with invalid arguments"
    )
    @pytest.mark.parametrize(
        ["payload", "expected_exception"],
        [
            [
                {
                    "username": "username2",
                    "email": "user2@mail.com",
                    "first_name": "first_name2",
                    "last_name": "last_name2",
                    "password": "password2"
                },
                None
            ],
            [
                {
                    "username": "  username2  ",
                    "email": "  user2@mail.com  ",
                    "first_name": "  first_name2  ",
                    "last_name": "  last_name2  ",
                    "password": "password2"
                },
                None
            ],
            [
                {
                    "username": None,
                    "email": "user2@mail.com",
                    "first_name": "first_name2",
                    "last_name": "last_name2",
                    "password": "password2"
                },
                ValidationError
            ],
            [
                {
                    "username": "username2",
                    "email": None,
                    "first_name": "first_name2",
                    "last_name": "last_name2",
                    "password": "password2"
                },
                ValidationError
            ],
            [
                {
                    "username": "username2",
                    "email": "user2@mail.com",
                    "first_name": None,
                    "last_name": "last_name2",
                    "password": "password2"
                },
                ValidationError
            ],
            [
                {
                    "username": "username2",
                    "email": "user2@mail.com",
                    "first_name": "first_name2",
                    "last_name": None,
                    "password": "password2"
                },
                ValidationError
            ],
            [
                {
                    "username": "username2",
                    "email": "user2@mail.com",
                    "first_name": "first_name2",
                    "last_name": "last_name2",
                    "password": None
                },
                ValidationError
            ],
            [
                {
                    "username": "username1",
                    "email": "user2@mail.com",
                    "first_name": "first_name2",
                    "last_name": "last_name2",
                    "password": "password2"
                },
                ValidationError
            ],
            [
                {
                    "username": "username2",
                    "email": "user1@mail.com",
                    "first_name": "first_name2",
                    "last_name": "last_name2",
                    "password": "password2"
                },
                ValidationError
            ]
        ]
    )
    def test_register_user(self, session, service, payload, expected_exception):
        self.TEST_REGISTER_USER_DATA.setup_and_commit(session)
        if expected_exception:
            with pytest.raises(expected_exception):
                service.register_user(payload, self.TEST_BASE_URL)
        else:
            user, verification_url = service.register_user(payload, self.TEST_BASE_URL)
            token = session.scalar(select(EmailVerificationToken).where(EmailVerificationToken.user_id == user.id))
            assert token is not None
            assert verification_url.split("/")[-1] == token.token
            assert token.user_id == user.id

            assert user.username == payload["username"].strip()
            assert user.email == payload["email"].strip()
            assert user.first_name == payload["first_name"].strip()
            assert user.last_name == payload["last_name"].strip()

    TEST_VERIFY_EMAIL_DATA = TestData({
        "user1": (User, {
            "username": "username1",
            "email": "user1@mail.com",
            "first_name": "first_name1",
            "last_name": "last_name1",
            "password_hash": "pass_hash1",
            "is_email_verified": True
        }),
        "token1": (EmailVerificationToken, {
            "user": "user1",
            "token": "token_value1",
            "is_used": False,
            "expires_at": utcnow() + timedelta(days=10)
        }),
        "token2": (EmailVerificationToken, {
            "user": "user1",
            "token": "token_value2",
            "is_used": True,
            "expires_at": utcnow() + timedelta(days=10)
        }),
        "token3": (EmailVerificationToken, {
            "user": "user1",
            "token": "token_value3",
            "is_used": False,
            "expires_at": utcnow() - timedelta(days=10) 
        })
    })

    @pytest.mark.parametrize(
        ["token_value", "expected_exception"],
        [
            ["token_value1", None],
            ["token_value2", ValidationError],
            ["token_value3", ValidationError],
            ["invalid_token", ValidationError]
        ]
    )
    def test_verify_email(self, session, service, token_value, expected_exception):
        self.TEST_VERIFY_EMAIL_DATA.setup_and_commit(session)
        if expected_exception:
            with pytest.raises(expected_exception):
                user = service.verify_email(token_value)
                assert user.is_email_verified
                updated_token = session.scalar(select(EmailVerificationToken).where(EmailVerificationToken.token == token_value))
                assert updated_token.is_used

    TEST_AUTHENTICATE_DATA = TestData({
        "user1": (User, {
            "username": "username1",
            "email": "user1@mail.com",
            "first_name": "first_name1",
            "last_name": "last_name1",
            "password_hash": hash_password("password1"),
            "is_email_verified": True
        }),
        "user2": (User, {
            "username": "username2",
            "email": "user2@mail.com",
            "first_name": "first_name2",
            "last_name": "last_name2",
            "password_hash": hash_password("password2"),
            "is_email_verified": False
        })
    })

    @pytest.mark.parametrize(
        ["identifier", "password", "expected_exception"],
        [
            ["username1", "password1", None],
            ["user1@mail.com", "password1", None],
            ["username2", "password2", AuthenticationError],
            ["username1", "invalid_password", AuthenticationError],
            ["invalid_identifier", "password1", AuthenticationError],
        ]
    )
    def test_authenticate(self, session, service, identifier, password, expected_exception):
        self.TEST_AUTHENTICATE_DATA.setup_and_commit(session)
        if expected_exception:
            with pytest.raises(expected_exception):
                service.authenticate(identifier, password)
        else:
            user = service.authenticate(identifier, password)
            assert user is not None
            assert user.username == identifier or user.email == identifier
            assert verify_password(password, user.password_hash)
