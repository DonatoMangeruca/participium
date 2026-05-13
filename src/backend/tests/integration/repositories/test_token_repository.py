import pytest
from tests.integration.fixtures import session
from participium.database import open_connection, create_all, get_session, close_connection
from participium.models.token import EmailVerificationToken
from participium.models.user import User
from participium.repositories.token_repository import TokenRepository
import datetime

USER1 = User(
    username="username1",
    email="user1@mail.com",
    first_name="first_name1",
    last_name="last_name1",
    password_hash = "password_hash"
)
USER2 = User(
    username="username2",
    email="user2@mail.com",
    first_name="first_name2",
    last_name="last_name2",
    password_hash = "password_hash"
)

@pytest.fixture
def user_session(session):
    session.add(USER1)
    session.add(USER2)
    session.commit()
    return session

@pytest.mark.integration
def test_add(user_session):
    repository = TokenRepository(user_session)
    token = EmailVerificationToken(
        user_id=USER1.id,
        token="example_token",
        expires_at = datetime.datetime.fromisoformat("2000-01-01")
    )
    repository.add(token)
    user_session.commit()
    added = user_session.get(EmailVerificationToken, token.id)
    assert added.id == token.id
    assert added.user_id == token.user_id
    assert added.token == token.token
    assert added.expires_at == token.expires_at
    assert added.is_used == False
