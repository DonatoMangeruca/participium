import pytest
from participium.models.token import EmailVerificationToken
from participium.models.user import User
from participium.repositories.token_repository import TokenRepository
from tests.integration.fixtures import session, user_factory, token_factory
from sqlalchemy.exc import IntegrityError
from datetime import datetime

@pytest.mark.integration
class TestTokenRepository:
    @pytest.fixture
    def repository(self, session):
        return TokenRepository(session)

    @pytest.mark.parametrize(
        ["token_str", "expires_at", "expected_exception"],
        [
            ["token", datetime.fromisoformat("2000-01-01"), False],
            [None, datetime.fromisoformat("2000-01-01"), True],
            ["token", None, True]
        ]
    )
    def test_add(self, session, repository, user_factory, token_str, expires_at, expected_exception):
        user = user_factory(username="user", email="user@mail.com", first_name="first", last_name="last")
        token = EmailVerificationToken(
            user_id=user.id,
            token=token_str,
            expires_at=expires_at
        )
        if expected_exception:
            with pytest.raises(IntegrityError):
                repository.add(token)
                session.commit()
        else:
            repository.add(token)
            session.commit()
            added = session.get(EmailVerificationToken, token.id)
            assert added.id == token.id
            assert added.user_id == token.user_id
            assert added.token == token.token
            assert added.expires_at == token.expires_at
    
    @pytest.fixture
    def setup_users(self, user_factory):
        return (
            user_factory("user1", "user1@mail.com", "first1", "last1"),
            user_factory("user2", "user2@mail.com", "first2", "last2"),
            user_factory("user3", "user3@mail.com", "first3", "last3"),
        )
    @pytest.fixture
    def setup_tokens(self, setup_users, token_factory):
        user1, user2, _ = setup_users
        return (
            token_factory(user1.id, "token1", expires_at="2000-01-01"),
            token_factory(user1.id, "token2", expires_at="2000-01-01"),
            token_factory(user2.id, "token3", expires_at="2000-01-01")
        )

    @pytest.mark.parametrize(
        ["token_str", "expected_token"],
        [
            ["token1", True],
            ["token2", True],
            ["invalid_token", False],
            [None, False]
        ]
    )
    def test_get_by_token(self, repository, setup_tokens, token_str: str, expected_token: bool):
        retrieved = repository.get_by_token(token_str)
        if expected_token:
            assert retrieved in setup_tokens
            token = [token for token in setup_tokens if token.id == retrieved.id][0]
            assert token.id == retrieved.id
            assert token.user_id == retrieved.user_id
            assert token.token == retrieved.token
            assert token.expires_at == retrieved.expires_at
        else:
            assert retrieved is None

    @pytest.mark.parametrize(
            ["username", "expected_tokens"],
            [
                ["user1", 2],
                ["user2", 1],
                ["user3", 0],
                ["user4", 0]
            ]
    )
    def test_list_for_user(self, repository, setup_tokens, setup_users, username, expected_tokens):
        user = [u for u in setup_users if u.username == username]
        user = user[0] if len(user) > 0 else None
        retrieved = repository.list_for_user(user.id if user else None)
        assert len(retrieved) == expected_tokens
        for token in retrieved:
            assert token in setup_tokens