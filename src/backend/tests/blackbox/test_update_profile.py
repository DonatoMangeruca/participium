from __future__ import annotations

import pytest

# Classe fittizia per simulare FileStorage (senza dipendenze esterne)
class FileStorage:
    def __init__(self, filename=None, content_type=None):
        self.filename = filename
        self.content_type = content_type

from participium.core.exceptions import ValidationError
from participium.models.enums import Role
from participium.models.user import User
from participium.services.user_service import UserService

@pytest.fixture
def user_service():
    return UserService()


@pytest.fixture
def base_user():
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
    return FileStorage(filename="avatar.png", content_type="image/png")

@pytest.mark.skip(reason="Function for updating the profile, not already implemented")
@pytest.mark.parametrize(
    "tc_id,username,first_name,last_name,email_notifications_enabled,has_profile_picture,"
    "expect_validation_error,expected_username,expected_first_name,expected_last_name,"
    "expected_notifications,expect_profile_picture_update",
    [
        # UP-01: username updated
        ("UP-01", "new_unique_username", None, None, None, False, False, "new_unique_username", "Test", "User", True, False),
        # UP-02: username already taken -> ValidationError
        ("UP-02", "already_taken", None, None, None, False, True, "original_username", "Test", "User", True, False),
        # UP-03: first_name updated
        ("UP-03", None, "Mario", None, None, False, False, "original_username", "Mario", "User", True, False),
        # UP-04: last_name updated
        ("UP-04", None, None, "Rossi", None, False, False, "original_username", "Test", "Rossi", True, False),
        # UP-05: notifications disabled
        ("UP-05", None, None, None, False, False, False, "original_username", "Test", "User", False, False),
        # UP-06: notifications enabled
        ("UP-06", None, None, None, True, False, False, "original_username", "Test", "User", True, False),
        # UP-07: profile picture updated
        ("UP-07", None, None, None, None, True, False, "original_username", "Test", "User", True, True),
        # UP-08: no changes
        ("UP-08", None, None, None, None, False, False, "original_username", "Test", "User", True, False),
        # UP-09: all fields updated
        ("UP-09", "new_unique_username", "Mario", "Rossi", True, True, False, "new_unique_username", "Mario", "Rossi", True, True),
    ],
    ids=["UP-01", "UP-02", "UP-03", "UP-04", "UP-05", "UP-06", "UP-07", "UP-08", "UP-09"],
)

def test_update_profile(
    user_service,
    base_user,
    valid_picture,
    tc_id,
    username,
    first_name,
    last_name,
    email_notifications_enabled,
    has_profile_picture,
    expect_validation_error,
    expected_username,
    expected_first_name,
    expected_last_name,
    expected_notifications,
    expect_profile_picture_update,
):
    profile_picture = valid_picture if has_profile_picture else None

    if expect_validation_error:
        with pytest.raises(ValidationError):
            user_service.update_profile(
                base_user,
                username=username,
                first_name=first_name,
                last_name=last_name,
                email_notifications_enabled=email_notifications_enabled,
                profile_picture=profile_picture,
            )
        return

    updated_user = user_service.update_profile(
        base_user,
        username=username,
        first_name=first_name,
        last_name=last_name,
        email_notifications_enabled=email_notifications_enabled,
        profile_picture=profile_picture,
    )

    assert updated_user.username == expected_username, tc_id
    assert updated_user.first_name == expected_first_name, tc_id
    assert updated_user.last_name == expected_last_name, tc_id
    assert updated_user.email_notifications_enabled == expected_notifications, tc_id

    if expect_profile_picture_update:
        assert updated_user.profile_picture_path is not None, tc_id
    else:
        assert updated_user.profile_picture_path == base_user.profile_picture_path, tc_id