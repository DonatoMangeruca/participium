from __future__ import annotations

from unittest.mock import MagicMock

import pytest

from participium.core.exceptions import ValidationError
from participium.models.enums import Role
from participium.models.user import User
from participium.services.user_service import UserService


@pytest.fixture
def user_service() -> UserService:
    session = MagicMock()
    user_repository = MagicMock()
    user_repository.get_by_username.return_value = None  # default: username libero
    storage_service = MagicMock()
    storage_service.save.return_value = "avatar.png"
    return UserService(
        session=session,
        user_repository=user_repository,
        storage_service=storage_service,
    )

@pytest.fixture
def base_user() -> User:
    return User(
        id=1,
        username="original_username",
        first_name="Test",
        last_name="User",
        email="testuser@example.com",
        password_hash="hashedpassword",
        role=Role.CITIZEN,
        category_id=None,
        is_active=True,
        is_email_verified=True,
        email_notifications_enabled=True,
        profile_picture_path=None,
        category=None,
        reports=[],
        notifications=[],
        verification_tokens=[],
    )


@pytest.fixture
def valid_picture():
    picture = MagicMock()
    picture.filename = "avatar.png"
    return picture

# We choose to maintain a single test function with multiple assertions for better readability of the distinct Equivalence Classes
# UP-01 — EC1×EC4×EC6×EC8×EC11 — no fields updated (R1, R2)
def test_UP01_no_fields_updated(user_service, base_user):
    result = user_service.update_profile(base_user)
    assert isinstance(result, User)
    assert result.username == "original_username"
    assert result.first_name == "Test"
    assert result.last_name == "User"
    assert result.email_notifications_enabled == True
    assert result.profile_picture_path is None
 
 
# UP-02 — EC2×EC4×EC6×EC8×EC11 — username updated (R1, R2)
def test_UP02_username_updated(user_service, base_user):
    result = user_service.update_profile(base_user, username="new_unique_username")
    assert isinstance(result, User)
    assert result.username == "new_unique_username"
    assert result.first_name == "Test"
    assert result.last_name == "User"
    assert result.email_notifications_enabled == True
    assert result.profile_picture_path is None
 
 
# UP-03 — EC3×EC4×EC6×EC8×EC11 — already taken username -> ValidationError (R3)
def test_UP03_taken_username_raises_validation_error(user_service, base_user):
    user_service.user_repository.get_by_username.return_value = User(id=99, username="already_taken")
    with pytest.raises(ValidationError):
        user_service.update_profile(base_user, username="already_taken")
 
 
# UP-04 — EC1×EC5×EC6×EC8×EC11 — first_name updated (R1, R2)
def test_UP04_first_name_updated(user_service, base_user):
    result = user_service.update_profile(base_user, first_name="Mario")
    assert isinstance(result, User)
    assert result.username == "original_username"
    assert result.first_name == "Mario"
    assert result.last_name == "User"
    assert result.email_notifications_enabled == True
    assert result.profile_picture_path is None
 
 
# UP-05 — EC1×EC4×EC7×EC8×EC11 — last_name updated (R1, R2)
def test_UP05_last_name_updated(user_service, base_user):
    result = user_service.update_profile(base_user, last_name="Rossi")
    assert isinstance(result, User)
    assert result.username == "original_username"
    assert result.first_name == "Test"
    assert result.last_name == "Rossi"
    assert result.email_notifications_enabled == True
    assert result.profile_picture_path is None
 
 
# UP-06 — EC1×EC4×EC6×EC9×EC11 — notifications enabled (R1, R2)
def test_UP06_notifications_enabled(user_service, base_user):
    base_user.email_notifications_enabled = False
    result = user_service.update_profile(base_user, email_notifications_enabled=True)
    assert isinstance(result, User)
    assert result.email_notifications_enabled == True
    assert result.username == "original_username"
    assert result.first_name == "Test"
    assert result.last_name == "User"
    assert result.profile_picture_path is None
 
 
# UP-07 — EC1×EC4×EC6×EC10×EC11 — notifications disabled (R1, R2)
def test_UP07_notifications_disabled(user_service, base_user):
    result = user_service.update_profile(base_user, email_notifications_enabled=False)
    assert isinstance(result, User)
    assert result.email_notifications_enabled == False
    assert result.username == "original_username"
    assert result.first_name == "Test"
    assert result.last_name == "User"
    assert result.profile_picture_path is None
 
 
# UP-08 — EC1×EC4×EC6×EC8×EC12 — profile picture updated (R1, R2)
def test_UP08_profile_picture_updated(user_service, base_user, valid_picture):
    result = user_service.update_profile(base_user, profile_picture=valid_picture)
    assert isinstance(result, User)
    assert result.profile_picture_path is not None
    assert result.username == "original_username"
    assert result.first_name == "Test"
    assert result.last_name == "User"
    assert result.email_notifications_enabled == True
 
 
# UP-09 — EC2×EC5×EC7×EC9×EC12 — all fields updated (R1)
def test_UP09_all_fields_updated(user_service, base_user, valid_picture):
    result = user_service.update_profile(
        base_user,
        username="new_unique_username",
        first_name="Mario",
        last_name="Rossi",
        email_notifications_enabled=True,
        profile_picture=valid_picture,
    )
    assert isinstance(result, User)
    assert result.username == "new_unique_username"
    assert result.first_name == "Mario"
    assert result.last_name == "Rossi"
    assert result.email_notifications_enabled == True
    assert result.profile_picture_path is not None