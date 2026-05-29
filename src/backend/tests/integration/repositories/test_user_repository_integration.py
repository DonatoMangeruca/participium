import pytest

from participium.repositories.user_repository import UserRepository
from participium.models.user import User
from participium.core.exceptions import NotFoundError
from tests.integration.fixtures import TestData, session
from sqlalchemy.exc import IntegrityError
from sqlalchemy import select

@pytest.mark.integration
class TestUserRepository:
    @pytest.fixture
    def repository(self, session):
        return UserRepository(session)

    @pytest.mark.parametrize(
        ["user", "expected_exception"],
        [
            [User(username="user", first_name="first", last_name="last", email="user@mail.com", password_hash="password_hash"), False],
            [User(username=None, first_name="first", last_name="last", email="user@mail.com", password_hash="password_hash"), True],
            [User(username="user", first_name=None, last_name="last", email="user@mail.com", password_hash="password_hash"), True],
            [User(username="user", first_name="first", last_name=None, email="user@mail.com", password_hash="password_hash"), True],
            [User(username="user", first_name="first", last_name="last", email=None, password_hash="password_hash"), True],
            [User(username="user", first_name="first", last_name="last", email="user@mail.com", password_hash=None), True],
        ]
    )
    def test_add(self, session, repository, user: User, expected_exception: bool):
        if expected_exception:
            with pytest.raises(IntegrityError):
                repository.add(user)
                session.commit()
        else:
            repository.add(user)
            session.commit()
            added = session.get(User, user.id)
            assert user.id == added.id
            assert user.username == added.username
            assert user.email == added.email
            assert user.password_hash == added.password_hash

    TEST_INPUT_DATA = TestData({
        "user1": (User, {
            "id": 1,
            "username": "username1",
            "email": "user1@mail.com",
            "first_name": "first1",
            "last_name": "last1",
            "password_hash": "pass_hash1"
        }),
        "user2": (User, {
            "id": 2,
            "username": "username2",
            "email": "user2@mail.com",
            "first_name": "first2",
            "last_name": "last2",
            "password_hash": "pass_hash2"
        }),
        "user3": (User, {
            "id": 3,
            "username": "username3",
            "email": "user3@mail.com",
            "first_name": "first3",
            "last_name": "last3",
            "password_hash": "pass_hash3"
        })
    })

    @pytest.mark.parametrize(
        ["user_id", "expected_user"],
        [
            [1, "user1"],
            [2, "user2"],
            [4, None]
        ]
    )
    def test_get_by_id(self, session, repository, user_id, expected_user):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        user = self.TEST_INPUT_DATA.get_by_id(expected_user)
        retrieved = repository.get_by_id(user_id)
        if expected_user is not None:
            assert user.id == retrieved.id
            assert user.username == retrieved.username
            assert user.email == retrieved.email
        else:
            assert retrieved is None

    @pytest.mark.parametrize(
        ["email", "expected_user"],
        [
            ["user1@mail.com", "user1"],
            ["invaliduser@mail.com", None],
            [None, None]
        ]
    )
    def test_get_by_email(self, session, repository, email, expected_user):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        user = self.TEST_INPUT_DATA.get_by_id(expected_user)
        retrieved = repository.get_by_email(email)
        if expected_user:
            assert user.id == retrieved.id
            assert user.username == retrieved.username
            assert user.email == retrieved.email
        else:
            assert retrieved is None
    
    @pytest.mark.parametrize(
        ["username", "expected_user"],
        [
            ["username1", "user1"],
            ["invalid_user", None],
            [None, None]
        ]
    )
    def test_get_by_username(self, session, repository, username, expected_user):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        user = self.TEST_INPUT_DATA.get_by_id(expected_user)
        retrieved = repository.get_by_username(username)
        if expected_user:
            assert user.id == retrieved.id
            assert user.username == retrieved.username
            assert user.email == retrieved.email
        else:
            assert retrieved is None
    
    @pytest.mark.parametrize(
        ["identifier", "expected_user"],
        [
            ["username1", "user1"],
            ["user1@mail.com", "user1"],
            ["invalid_identifier", None],
            [None, None]
        ]
    )
    def test_get_by_username_or_email(self, session, repository, identifier, expected_user):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        user = self.TEST_INPUT_DATA.get_by_id(expected_user)
        retrieved = repository.get_by_username_or_email(identifier)
        if expected_user:
            assert user.id == retrieved.id
            assert user.username == retrieved.username
            assert user.email == retrieved.email
        else:
            assert retrieved is None
    
    @pytest.mark.parametrize(
        ["expected_users"],
        [[["user1", "user2", "user3"]]]       
    )
    def test_list_all(self, session, repository, expected_users):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        users = [self.TEST_INPUT_DATA.get_by_id(u) for u in expected_users]
        retrieved = repository.list_all()
        assert len(retrieved) == len(users)
        for user in retrieved:
            assert user in users

    @pytest.mark.parametrize(
        ["to_delete"],
        [["user1"], ["user2"], ["user3"]]
    )
    def test_delete(self, session, repository, to_delete):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        to_delete = self.TEST_INPUT_DATA.get_by_id(to_delete)
        users = list(session.scalars(select(User)))
        
        repository.delete(to_delete)
        session.commit()
        
        remaining_users = list(session.scalars(select(User)))
        assert len(remaining_users) == len(users)-1
        assert to_delete not in remaining_users