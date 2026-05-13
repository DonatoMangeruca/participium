import pytest
from tests.integration.fixtures import session
from participium.database import open_connection, create_all, get_session, close_connection
from participium.models.token import EmailVerificationToken
from participium.models.user import User
from participium.repositories.token_repository import TokenRepository
from sqlalchemy import select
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
USER3 = User(
    username="username3",
    email="user3@mail.com",
    first_name="first_name3",
    last_name="last_name3",
    password_hash = "password_hash"
)

@pytest.fixture
def user_session(session):
    session.add_all([USER1, USER2, USER3])
    session.commit()
    return session

TOKEN1 = EmailVerificationToken(
    user = USER1,
    token = "token1",
    expires_at = datetime.datetime.fromisoformat("2000-01-01"),
    is_used = False
)
TOKEN2 = EmailVerificationToken(
    user = USER1,
    token = "token2",
    expires_at = datetime.datetime.fromisoformat("2000-10-10"),
    is_used = False
)
TOKEN3 = EmailVerificationToken(
    user = USER2,
    token = "token3",
    expires_at = datetime.datetime.fromisoformat("2002-05-08"),
    is_used = False
)

@pytest.fixture
def token_session(user_session):
    user_session.add_all([TOKEN1, TOKEN2, TOKEN3])
    user_session.commit()
    return user_session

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

@pytest.mark.integration
@pytest.mark.parametrize(
    ["token_str", "expected_token"],
    [
        ["token1", TOKEN1],
        ["token2", TOKEN2],
        ["token3", TOKEN3],
        ["invalid_token", None],
        [None, None]
    ]
)
def test_get_by_token(token_session, token_str, expected_token):
    repository = TokenRepository(token_session)
    token = repository.get_by_token(token_str)
    if expected_token is None:
        assert token is None
    else:
        assert token.token == expected_token.token
        assert token.user == expected_token.user

@pytest.mark.integration
@pytest.mark.parametrize(
    ["user", "expected_tokens"],
    [
        [USER1, [TOKEN1, TOKEN2]],
        [USER2, [TOKEN3]],
        [USER3, []],
        [None, []]
    ]
)
def test_list_for_user(token_session, user, expected_tokens):
    repository = TokenRepository(token_session)
    tokens = repository.list_for_user(user.id if user is not None else None)
    assert len(tokens) == len(expected_tokens)
    token_ids = [token.id for token in expected_tokens]
    listed_token_ids = [token.id for token in tokens]
    for id in listed_token_ids:
        assert id in token_ids