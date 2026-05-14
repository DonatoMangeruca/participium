import pytest

from participium.repositories.user_repository import UserRepository
from participium.models.user import User
from sqlalchemy.exc import IntegrityError
from sqlalchemy import select

@pytest.mark.integration
class TestUserRepository:
    @pytest.fixture
    def repository(self, session):
        return UserRepository(session)

    @pytest.fixture
    def setup_users(self, user_factory):
        return (
            user_factory("user1", "user1@mail.com", "first1", "last1"),
            user_factory("user2", "user2@mail.com", "first2", "last2"),
            user_factory("user3", "user3@mail.com", "first3", "last3"),
            user_factory("user4", "user4@mail.com", "first4", "last4")
        )

    @pytest.mark.parametrize(
        ["user", "expected_exception"],
        [
            [User(username="user", first_name="first", last_name="last", email="user@mail.com", password_hash="password_hash"), False],
            [User(username=None, first_name="first", last_name="last", email="user@mail.com", password_hash="password_hash"), True],
            [User(username="user", first_name=None, last_name="last", email="user@mail.com", password_hash="password_hash"), True],
            [User(username="user", first_name="first", last_name=None, email="user@mail.com", password_hash="password_hash"), True],
            [User(username="user", first_name="first", last_name="last", email="user@mail.com", password_hash="password_hash"), True],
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

    @pytest.mark.parametrize(
        ["user_id", "expected_user"],
        [
            [1, True],
            [5, False],
            [None, False]
        ]
    )
    def test_get_by_id(self, repository, setup_users, user_id, expected_user):
        retrieved = repository.get_by_id(user_id)
        user = [u for u in setup_users if u.id == user_id][0] if expected_user else None
        if expected_user:
            assert user.id == retrieved.id
        else:
            assert retrieved is None

    @pytest.mark.parametrize(
        ["email", "expected_user"],
        [
            ["user1@mail.com", True],
            ["invaliduser@mail.com", False],
            [None, False]
        ]
    )
    def test_get_by_email(self, repository, setup_users, email, expected_user):
        retrieved = repository.get_by_email(email)
        user = [u for u in setup_users if u.email == email][0] if expected_user else None
        if expected_user:
            assert user.id == retrieved.id
            assert user.email == retrieved.email
        else:
            assert retrieved is None
    
    @pytest.mark.parametrize(
        ["username", "expected_user"],
        [
            ["user1", True],
            ["invaliduser", False],
            [None, False]
        ]
    )
    def test_get_by_username(self, repository, setup_users, username, expected_user):
        retrieved = repository.get_by_username(username)
        user = [u for u in setup_users if u.username == username][0] if expected_user else None
        if expected_user:
            assert user.id == retrieved.id
            assert user.username == retrieved.username
        else:
            assert retrieved is None
    
    @pytest.mark.parametrize(
        ["identifier", "expected_user"],
        [
            ["user1", True],
            ["user1@mail.com", True],
            ["invalid_identifier", False],
            [None, False]
        ]
    )
    def test_get_by_username_or_email(self, repository, setup_users, identifier, expected_user):
        retrieved = repository.get_by_username_or_email(identifier)
        user = [u for u in setup_users if u.username == identifier or u.email == identifier][0] if expected_user else None
        if expected_user:
            assert user.id == retrieved.id
            assert user.username == retrieved.username
            assert user.email == retrieved.email
        else:
            assert retrieved is None
    
    def test_list_all(self, repository, setup_users):
        retrieved = repository.list_all()
        assert len(retrieved) == len(setup_users)
        for user in retrieved:
            assert user in setup_users
    
    @pytest.mark.parametrize(
        ["to_delete"],
        [[0],[1],[2],[3]]
    )
    def test_delete(self, session, repository, setup_users, to_delete):
        deleted = setup_users[to_delete]
        repository.delete(deleted)
        session.commit()
        remaining_users = list(session.scalars(select(User)))
        assert len(remaining_users) == len(setup_users)-1
        assert deleted not in remaining_users