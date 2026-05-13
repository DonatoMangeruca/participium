import pytest

from participium.database import open_connection, create_all, get_session, close_connection
from participium.repositories.user_repository import UserRepository
from participium.models.user import User
from participium.models.enums import Role
from sqlalchemy.exc import IntegrityError
from sqlalchemy import select

def _get_user(id, username, email, first_name, last_name):
    return User(
        id=id,
        username=username,
        email=email,
        password_hash="password_hash",
        first_name = first_name,
        last_name = last_name
    )

USER1 = _get_user(1, "user1", "user1@mail.com", "first_name1", "last_name1")
USER2 = _get_user(2, "user2", "user2@mail.com", "first_name2", "last_name2")
USER3 = _get_user(3, "user3", "user3@mail.com", "first_name3", "last_name3")

USERS = [USER1, USER2, USER3]

@pytest.fixture
def session(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite+pysqlite:///:memory:")
    open_connection()
    create_all()
    yield get_session()
    close_connection()

@pytest.fixture
def prepared_session(session):
    session.add_all(USERS)
    session.commit()
    return session

@pytest.mark.integration
def test_add(session):
    repository = UserRepository(session)
    user = USER1
    repository.add(user)
    session.commit()

    added = session.get(User, USER1.id)
    assert user.id == added.id
    assert user.username == added.username
    assert user.email == added.email
    assert user.first_name == added.first_name
    assert user.last_name == added.last_name
    assert added.password_hash == "password_hash"
    assert added.role == Role.CITIZEN
    assert added.category_id == None
    assert added.is_active == True
    assert added.is_email_verified == False
    assert added.email_notifications_enabled == True
    assert added.profile_picture_path == None

@pytest.mark.integration
@pytest.mark.parametrize(
    ["user_id", "expected_user"],
    [[USER1.id, USER1], [4, None], [None, None]]
)
def test_get_by_id(prepared_session, user_id, expected_user):
    repository = UserRepository(prepared_session)
    retrieved = repository.get_by_id(user_id)
    if expected_user is not None:
        assert retrieved.id == expected_user.id
    else:
        assert retrieved is None

@pytest.mark.integration
@pytest.mark.parametrize(
    ["email", "expected_user"],
    [[USER1.email, USER1], ["invalid@mail.com", None], [None, None]]
)
def test_get_by_email(prepared_session, email, expected_user):
    repository = UserRepository(prepared_session)
    retrieved = repository.get_by_email(email)
    if expected_user is not None:
        assert retrieved.id == expected_user.id
    else:
        assert retrieved is None

@pytest.mark.integration
@pytest.mark.parametrize(
    ["username", "expected_user"],
    [[USER1.username, USER1], ["invalidusername", None], [None, None]]
)
def test_get_by_username(prepared_session, username, expected_user):
    repository = UserRepository(prepared_session)
    retrieved = repository.get_by_username(username)
    if expected_user is not None:
        assert retrieved.id == expected_user.id
    else:
        assert retrieved is None

@pytest.mark.integration
@pytest.mark.parametrize(
    ["username_or_email", "expected_user"],
    [[USER1.email, USER1], [USER1.username, USER1.username], ["invalid_identifier", None], [None, None]]
)
def test_get_by_username_or_email(prepared_session, username_or_email, expected_user):
    repository = UserRepository(prepared_session)
    retrieved = repository.get_by_username_or_email(username_or_email)
    if expected_user is not None:
        assert retrieved.id == expected_user.id
    else:
        assert retrieved is None

@pytest.mark.integration
def test_list_all(prepared_session):
    repository = UserRepository(prepared_session)
    retrieved = repository.list_all()
    retrieved_ids = [ret.id for ret in retrieved]
    user_ids = [USER1.id, USER2.id, USER3.id]
    assert len(retrieved_ids) == 3
    for id in retrieved_ids:
        assert id in user_ids

@pytest.mark.integration
def test_delete(prepared_session):
    repository = UserRepository(prepared_session)
    repository.delete(USER1)
    prepared_session.commit()
    remaining_users = list(prepared_session.scalars(select(User)))
    remaining_users_ids = [user.id for user in remaining_users]
    user_ids = [USER2.id, USER3.id]
    assert len(remaining_users_ids) == 2
    for id in remaining_users_ids:
        assert id in user_ids