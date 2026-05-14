import pytest
from tests.integration.fixtures import TestSession, create_user, create_token
from participium.models.token import EmailVerificationToken
from participium.models.user import User
from participium.repositories.token_repository import TokenRepository
from datetime import datetime

def create_user(username, email, first_name, last_name, password_hash="hash"):
    return User(
        username=username,
        email=email,
        first_name=first_name,
        last_name=last_name,
        password_hash=password_hash
    )

def create_token(user_id, token, expires_at, is_used=False):
    return EmailVerificationToken(
        user_id=user_id,
        token=token,
        expires_at=datetime.fromisoformat(expires_at),
        is_used=is_used
    )

@pytest.mark.integration
class TestTokenRepository(TestSession):
    @pytest.fixture(autouse=True)
    def setup_repository(self, setup_session):
        self.repository = TokenRepository(self.session)
        yield

    @pytest.mark.parametrize(
        ["token_str", "expected_result"],
        [
            ["token1", True],
            ["token2", True],
            ["token3", True],
            ["invalid_token", False],
            [None, False]
        ]
    )
    def test_get_by_token(self, token_str, expected_result):
        user = create_user("user", "user@mail.com", "first", "last")
        self.session.add(user)
        self.session.commit()
        expected_token = create_token(user.id, token_str, "2000-01-01")
        if expected_result:
            self.session.add(expected_token)
            self.session.commit()

        token = self.repository.get_by_token(token_str)
        if not expected_result:
            assert token is None
        else:
            assert token.id == expected_token.id
            assert token.token == expected_token.token