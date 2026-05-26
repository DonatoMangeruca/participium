import pytest
from unittest.mock import Mock

from sqlalchemy.orm import Session

from participium.models.user import User
from participium.repositories.user_repository import UserRepository
from tests.unit.fixtures import session_mock

@pytest.mark.unit
class TestUserRepository:
    @pytest.fixture
    def user_repository(self, session_mock):
        return UserRepository(session=session_mock)

    def test_add(self, user_repository, session_mock):
        user = User(
            id=1,
            username="username1",
            email="user1@mail.com",
        )

        result = user_repository.add(user)

        session_mock.add.assert_called_once_with(user)
        assert result == user

    def test_get_by_id(self, user_repository, session_mock):
        user = User(
            id=1,
            username="username1",
            email="john@example.com",
        )

        session_mock.scalar.return_value = user

        result = user_repository.get_by_id(1)

        session_mock.scalar.assert_called_once()
        assert result == user

    def test_get_by_email(self, user_repository, session_mock):
        user = User(
            id=1,
            username="username1",
            email="john@example.com",
        )

        session_mock.scalar.return_value = user

        result = user_repository.get_by_email("john@example.com")

        session_mock.scalar.assert_called_once()
        assert result == user

    def test_get_by_username(self, user_repository, session_mock):
        user = User(
            id=1,
            username="username1",
            email="john@example.com",
        )

        session_mock.scalar.return_value = user

        result = user_repository.get_by_username("username1")

        session_mock.scalar.assert_called_once()
        assert result == user

    def test_get_by_username_or_email(
        self,
        user_repository,
        session_mock,
    ):
        user = User(
            id=1,
            username="username1",
            email="john@example.com",
        )

        session_mock.scalar.return_value = user

        result = user_repository.get_by_username_or_email(
            "john@example.com",
        )

        session_mock.scalar.assert_called_once()
        assert result == user

    def test_list_all(self, user_repository, session_mock):
        users = [
            User(
                id=1,
                username="username1",
                email="john@example.com",
            ),
            User(
                id=2,
                username="asmith",
                email="anna@example.com",
            ),
        ]

        results = Mock()
        results.unique.return_value = users

        session_mock.scalars.return_value = results

        result = user_repository.list_all()

        session_mock.scalars.assert_called_once()

        assert result == users

    def test_delete(self, user_repository, session_mock):
        user = User(
            id=1,
            username="username1",
            email="john@example.com",
        )

        user_repository.delete(user)

        session_mock.delete.assert_called_once_with(user)