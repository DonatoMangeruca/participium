from __future__ import annotations

from types import SimpleNamespace
from unittest.mock import MagicMock

import pytest

from participium.core.exceptions import ValidationError
from participium.models.enums import Role
from participium.models.user import User
from participium.services.user_service import UserService


pytestmark = pytest.mark.whitebox


@pytest.fixture
def user_service() -> UserService:
	session = MagicMock()
	user_repository = MagicMock()
	category_repository = MagicMock()
	return UserService(
		session=session,
		user_repository=user_repository,
		category_repository=category_repository,
	)


@pytest.fixture
def target_user() -> User:
	return User(
		id=1,
		username="old_username",
		first_name="Old",
		last_name="User",
		email="old_email@example.com",
		role=Role.CITIZEN,
		category_id=1,
		is_active=False,
		email_notifications_enabled=False,
	)


def test_update_user_nc1_username_already_used(user_service: UserService, target_user: User) -> None:
	user_service.get_user = MagicMock(return_value=target_user)
	user_service.user_repository.get_by_username.return_value = User(id=99, username="new_username")

	payload = {"username": "new_username"}

	with pytest.raises(ValidationError):
		user_service.update_user(1, payload)

	user_service.user_repository.get_by_username.assert_called_once_with("new_username")
	user_service.session.commit.assert_not_called()


def test_update_user_nc2_email_already_used(user_service: UserService, target_user: User) -> None:
	user_service.get_user = MagicMock(return_value=target_user)
	user_service.user_repository.get_by_username.return_value = None
	user_service.user_repository.get_by_email.return_value = User(id=88, email="used@example.com")

	payload = {
		"username": "valid_username",
		"email": "used@example.com",
	}

	with pytest.raises(ValidationError):
		user_service.update_user(1, payload)

	user_service.user_repository.get_by_email.assert_called_once_with("used@example.com")
	user_service.session.commit.assert_not_called()


def test_update_user_nc3_full_valid_update(user_service: UserService, target_user: User) -> None:
	user_service.get_user = MagicMock(return_value=target_user)
	user_service.user_repository.get_by_username.return_value = None
	user_service.user_repository.get_by_email.return_value = None
	user_service._parse_role = MagicMock(return_value=Role.ADMIN)
	user_service._resolve_operator_category = MagicMock(return_value=SimpleNamespace(id=2))

	payload = {
		"username": "new_valid_user",
		"email": "new_valid@example.com",
		"role": "admin",
		"category_id": 2,
		"is_active": True,
		"email_notifications_enabled": True,
		"first_name": "  Mario  ",
		"last_name": 123,
	}

	updated_user = user_service.update_user(1, payload)

	assert updated_user is target_user
	assert updated_user.username == "new_valid_user"
	assert updated_user.email == "new_valid@example.com"
	assert updated_user.first_name == "Mario"
	assert updated_user.last_name == 123
	assert updated_user.role == Role.ADMIN
	assert updated_user.category_id == 2
	assert updated_user.is_active is True
	assert updated_user.email_notifications_enabled is True
	user_service._parse_role.assert_called_once_with("admin")
	user_service._resolve_operator_category.assert_called_once_with(Role.ADMIN, 2)
	user_service.session.commit.assert_called_once()


def test_update_user_nc4_partial_valid_update(user_service: UserService, target_user: User) -> None:
	user_service.get_user = MagicMock(return_value=target_user)
	user_service.user_repository.get_by_username.return_value = None
	user_service.user_repository.get_by_email.return_value = None

	payload = {
		"username": "just_username",
		"email": "just_email@example.com",
	}

	updated_user = user_service.update_user(1, payload)

	assert updated_user is target_user
	assert updated_user.username == "just_username"
	assert updated_user.email == "just_email@example.com"
	assert updated_user.role == Role.CITIZEN
	assert updated_user.category_id == 1
	assert updated_user.is_active is False
	assert updated_user.email_notifications_enabled is False
	user_service.session.commit.assert_called_once()


def test_update_user_loop_zero_updates_without_loop_fields(user_service: UserService, target_user: User) -> None:
	user_service.get_user = MagicMock(return_value=target_user)
	user_service.user_repository.get_by_username.return_value = None
	user_service.user_repository.get_by_email.return_value = None

	payload = {
		"is_active": False,
		"email_notifications_enabled": False,
	}

	updated_user = user_service.update_user(1, payload)

	assert updated_user is target_user
	assert updated_user.is_active is False
	assert updated_user.email_notifications_enabled is False
	user_service.session.commit.assert_called_once()


def test_update_user_loop_one_update_strips_string(user_service: UserService, target_user: User) -> None:
	user_service.get_user = MagicMock(return_value=target_user)
	user_service.user_repository.get_by_username.return_value = None
	user_service.user_repository.get_by_email.return_value = None

	payload = {
		"first_name": "  Anna  ",
	}

	updated_user = user_service.update_user(1, payload)

	assert updated_user is target_user
	assert updated_user.first_name == "Anna"
	user_service.session.commit.assert_called_once()


def test_update_user_category_none_only_category_id(user_service: UserService, target_user: User) -> None:
	user_service.get_user = MagicMock(return_value=target_user)
	user_service.user_repository.get_by_username.return_value = None
	user_service.user_repository.get_by_email.return_value = None
	user_service._resolve_operator_category = MagicMock(return_value=None)

	payload = {
		"category_id": 999,
	}

	updated_user = user_service.update_user(1, payload)

	assert updated_user is target_user
	assert updated_user.role == Role.CITIZEN
	assert updated_user.category_id is None
	user_service._resolve_operator_category.assert_called_once_with(Role.CITIZEN, 999)
	user_service.session.commit.assert_called_once()
