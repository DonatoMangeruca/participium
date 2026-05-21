from __future__ import annotations

import pytest

from participium.core.exceptions import ValidationError
from participium.models.enums import Role
from participium.models.user import User
from participium.services.user_service import UserService

# Classe stub fittizia per simulare FileStorage (senza dipendenze esterne)
class FileStorage:
    def __init__(self, filename=None, content_type=None):
        self.filename = filename
        self.content_type = content_type

# Classe stub per UserService, con implementazione fittizia di update_profile
class UserServiceStub(UserService):
    TAKEN_USERNAMES = {"already_taken"}
 
    def update_profile(
        self,
        user,
        username=None,
        first_name=None,
        last_name=None,
        email_notifications_enabled=None,
        profile_picture=None,
    ):
        if username is not None and username in self.TAKEN_USERNAMES:
            raise ValidationError("Username already taken")
        if username is not None:
            user.username = username
        if first_name is not None:
            user.first_name = first_name
        if last_name is not None:
            user.last_name = last_name
        if email_notifications_enabled is not None:
            user.email_notifications_enabled = email_notifications_enabled
        if profile_picture is not None:
            user.profile_picture_path = profile_picture.filename
        return user

@pytest.fixture
def user_service():
    # Per ora uso uno stub
    # return userService();
    return UserServiceStub()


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


# Approccio analizzando i singoli test cases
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
 
 
# UP-03 — EC3×EC4×EC6×EC8×EC11 — already taken username → ValidationError (R3)
def test_UP03_taken_username_raises_validation_error(user_service, base_user):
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


# Vecchia implementazione (non avevamo ancora visto gli stub)
# Approccio analizzando i test cases in un unico test parametrizzato
# @pytest.mark.skip(reason="Function for updating the profile, not already implemented")
# @pytest.mark.parametrize(
#     "tc_id,username,first_name,last_name,email_notifications_enabled,has_profile_picture,"
#     "expect_validation_error,expected_username,expected_first_name,expected_last_name,"
#     "expected_notifications,expect_profile_picture_update",
#     [
#         # UP-01: username updated
#         ("UP-01", "new_unique_username", None, None, None, False, False, "new_unique_username", "Test", "User", True, False),
#         # UP-02: username already taken -> ValidationError
#         ("UP-02", "already_taken", None, None, None, False, True, "original_username", "Test", "User", True, False),
#         # UP-03: first_name updated
#         ("UP-03", None, "Mario", None, None, False, False, "original_username", "Mario", "User", True, False),
#         # UP-04: last_name updated
#         ("UP-04", None, None, "Rossi", None, False, False, "original_username", "Test", "Rossi", True, False),
#         # UP-05: notifications disabled
#         ("UP-05", None, None, None, False, False, False, "original_username", "Test", "User", False, False),
#         # UP-06: notifications enabled
#         ("UP-06", None, None, None, True, False, False, "original_username", "Test", "User", True, False),
#         # UP-07: profile picture updated
#         ("UP-07", None, None, None, None, True, False, "original_username", "Test", "User", True, True),
#         # UP-08: no changes
#         ("UP-08", None, None, None, None, False, False, "original_username", "Test", "User", True, False),
#         # UP-09: all fields updated
#         ("UP-09", "new_unique_username", "Mario", "Rossi", True, True, False, "new_unique_username", "Mario", "Rossi", True, True),
#     ],
#     ids=["UP-01", "UP-02", "UP-03", "UP-04", "UP-05", "UP-06", "UP-07", "UP-08", "UP-09"],
# )

# def test_update_profile(
#     user_service,
#     base_user,
#     valid_picture,
#     tc_id,
#     username,
#     first_name,
#     last_name,
#     email_notifications_enabled,
#     has_profile_picture,
#     expect_validation_error,
#     expected_username,
#     expected_first_name,
#     expected_last_name,
#     expected_notifications,
#     expect_profile_picture_update,
# ):
#     profile_picture = valid_picture if has_profile_picture else None

#     if expect_validation_error:
#         with pytest.raises(ValidationError):
#             user_service.update_profile(
#                 base_user,
#                 username=username,
#                 first_name=first_name,
#                 last_name=last_name,
#                 email_notifications_enabled=email_notifications_enabled,
#                 profile_picture=profile_picture,
#             )
#         return

#     updated_user = user_service.update_profile(
#         base_user,
#         username=username,
#         first_name=first_name,
#         last_name=last_name,
#         email_notifications_enabled=email_notifications_enabled,
#         profile_picture=profile_picture,
#     )

#     assert updated_user.username == expected_username, tc_id
#     assert updated_user.first_name == expected_first_name, tc_id
#     assert updated_user.last_name == expected_last_name, tc_id
#     assert updated_user.email_notifications_enabled == expected_notifications, tc_id

#     if expect_profile_picture_update:
#         assert updated_user.profile_picture_path is not None, tc_id
#     else:
#         assert updated_user.profile_picture_path == base_user.profile_picture_path, tc_id