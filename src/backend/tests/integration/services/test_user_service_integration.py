from __future__ import annotations

from datetime import datetime
from unittest.mock import Mock

import pytest
from sqlalchemy import or_, select
from werkzeug.datastructures import FileStorage

from participium.core.exceptions import NotFoundError, ValidationError
from participium.models.category import Category
from participium.models.enums import NotificationType, ReportStatus, Role
from participium.models.message import Message
from participium.models.notification import Notification
from participium.models.report import Report, ReportFollower, ReportStatusHistory
from participium.models.token import EmailVerificationToken
from participium.models.user import User
from participium.repositories.category_repository import CategoryRepository
from participium.repositories.notification_repository import NotificationRepository
from participium.repositories.token_repository import TokenRepository
from participium.repositories.user_repository import UserRepository
from participium.services.storage_service import StorageService
from participium.services.user_service import UserService
from tests.integration.fixtures import TestData, session

@pytest.mark.integration
class TestUserService:
    @pytest.fixture
    def user_repository(self, session):
        return UserRepository(session)

    @pytest.fixture
    def category_repository(self, session):
        return CategoryRepository(session)

    @pytest.fixture
    def token_repository(self, session):
        return TokenRepository(session)

    @pytest.fixture
    def notification_repository(self, session):
        return NotificationRepository(session)

    @pytest.fixture
    def storage_service(self):
        storage = Mock(spec=StorageService)
        storage.save.return_value = "profile_picture.jpg"
        return storage

    @pytest.fixture
    def service(
        self,
        session,
        user_repository,
        category_repository,
        token_repository,
        notification_repository,
        storage_service,
    ):
        return UserService(
            session,
            user_repository,
            category_repository,
            token_repository,
            notification_repository,
            storage_service,
        )

    TEST_USERS_DATA = TestData({
        "user1": (User, {
            "id": 1,
            "username": "username1",
            "email": "user1@mail.com",
            "first_name": "first_name1",
            "last_name": "last_name1",
            "password_hash": "pass_hash1",
            "email_notifications_enabled": False,
            "profile_picture_path": "images/profile_picture1.jpg",
        }),
        "user2": (User, {
            "id": 2,
            "username": "username2",
            "email": "user2@mail.com",
            "first_name": "first_name2",
            "last_name": "last_name2",
            "password_hash": "pass_hash2",
            "email_notifications_enabled": True,
            "profile_picture_path": "images/profile_picture2.jpg",
        }),
        "user3": (User, {
            "id": 3,
            "username": "username3",
            "email": "user3@mail.com",
            "first_name": "first_name3",
            "last_name": "last_name3",
            "password_hash": "pass_hash3",
            "email_notifications_enabled": True,
            "profile_picture_path": "images/profile_picture3.jpg",
        }),
    })

    TEST_CREATE_USER_DATA = TestData({
        "category1": (Category, {
            "id": 1,
            "name": "category_name1",
            "is_active": True,
        }),
        "user1": (User, {
            "username": "username1",
            "email": "user1@mail.com",
            "first_name": "first_name1",
            "last_name": "last_name1",
            "password_hash": "pass_hash1",
        }),
        "user2": (User, {
            "username": "username2",
            "email": "user2@mail.com",
            "first_name": "first_name2",
            "last_name": "last_name2",
            "password_hash": "pass_hash2",
        }),
        "user3": (User, {
            "username": "username3",
            "email": "user3@mail.com",
            "first_name": "first_name3",
            "last_name": "last_name3",
            "password_hash": "pass_hash3",
        }),
    })

    TEST_UPDATE_USER_DATA = TestData({
        "category1": (Category, {
            "id": 1,
            "name": "category_name1",
            "is_active": True,
        }),
        "category2": (Category, {
            "id": 2,
            "name": "category_name2",
            "is_active": True,
        }),
        "user1": (User, {
            "id": 1,
            "username": "username1",
            "email": "user1@mail.com",
            "first_name": "first_name1",
            "last_name": "last_name1",
            "password_hash": "pass_hash1",
            "email_notifications_enabled": False,
            "profile_picture_path": "images/profile_picture1.jpg",
        }),
        "user2": (User, {
            "id": 2,
            "username": "username2",
            "email": "user2@mail.com",
            "first_name": "first_name2",
            "last_name": "last_name2",
            "password_hash": "pass_hash2",
            "email_notifications_enabled": True,
            "profile_picture_path": "images/profile_picture2.jpg",
        }),
        "user3": (User, {
            "id": 3,
            "username": "username3",
            "email": "user3@mail.com",
            "first_name": "first_name3",
            "last_name": "last_name3",
            "password_hash": "pass_hash3",
            "email_notifications_enabled": True,
            "profile_picture_path": "images/profile_picture3.jpg",
        }),
        "operator1": (User, {
            "id": 4,
            "username": "operator_username1",
            "email": "operator1@mail.com",
            "first_name": "first_name4",
            "last_name": "last_name4",
            "password_hash": "pass_hash4",
            "email_notifications_enabled": True,
            "role": Role.OPERATOR,
            "category": "category1",
        }),
    })

    TEST_DELETE_ACCOUNT_DATA = TestData({
        "user1": (User, {
            "username": "username1",
            "email": "user1@mail.com",
            "first_name": "first_name1",
            "last_name": "last_name1",
            "password_hash": "pass_hash1",
            "email_notifications_enabled": False,
            "profile_picture_path": "images/profile_picture1.jpg",
        }),
        "user2": (User, {
            "username": "username2",
            "email": "user2@mail.com",
            "first_name": "first_name2",
            "last_name": "last_name2",
            "password_hash": "pass_hash2",
            "email_notifications_enabled": True,
            "profile_picture_path": "images/profile_picture2.jpg",
        }),
        "user3": (User, {
            "username": "username3",
            "email": "user3@mail.com",
            "first_name": "first_name3",
            "last_name": "last_name3",
            "password_hash": "pass_hash3",
            "email_notifications_enabled": True,
            "profile_picture_path": "images/profile_picture3.jpg",
        }),
        "operator1": (User, {
            "username": "operator_username1",
            "email": "operator1@mail.com",
            "first_name": "operator_first1",
            "last_name": "operator_last1",
            "password_hash": "operator_hash1",
            "email_notifications_enabled": False,
            "role": Role.OPERATOR,
        }),
        "category1": (Category, {
            "name": "category_name1",
            "is_active": True,
        }),
        "category2": (Category, {
            "name": "category_name2",
            "is_active": True,
        }),
        "token1": (EmailVerificationToken, {
            "user": "user1",
            "token": "user_token1",
            "expires_at": datetime.fromisoformat("2020-01-01"),
        }),
        "token2": (EmailVerificationToken, {
            "user": "user2",
            "token": "user_token2",
            "expires_at": datetime.fromisoformat("2010-05-02"),
        }),
        "token3": (EmailVerificationToken, {
            "user": "user3",
            "token": "user_token3",
            "expires_at": datetime.fromisoformat("2016-12-12"),
        }),
        "report1": (Report, {
            "title": "report_title1",
            "description": "report_description1",
            "latitude": 10.0,
            "longitude": 20.0,
            "is_anonymous": False,
            "status": ReportStatus.IN_PROGRESS,
            "rejection_reason": None,
            "reporter": "user1",
            "category": "category1",
        }),
        "report2": (Report, {
            "title": "report_title2",
            "description": "report_description2",
            "latitude": 30.0,
            "longitude": 40.0,
            "is_anonymous": False,
            "status": ReportStatus.ASSIGNED,
            "rejection_reason": None,
            "reporter": "user2",
            "category": "category2",
        }),
        "report_follower1": (ReportFollower, {
            "report": "report1",
            "user": "user2",
        }),
        "report_follower2": (ReportFollower, {
            "report": "report1",
            "user": "user3",
        }),
        "report_follower3": (ReportFollower, {
            "report": "report2",
            "user": "user1",
        }),
        "message1": (Message, {
            "report": "report1",
            "sender": "user1",
            "recipient": "user2",
            "body": "msg_body1",
        }),
        "message2": (Message, {
            "report": "report1",
            "sender": "user1",
            "recipient": "user3",
            "body": "msg_body2",
        }),
        "message3": (Message, {
            "report": "report2",
            "sender": "user2",
            "recipient": "user1",
            "body": "msg_body3",
        }),
        "message4": (Message, {
            "report": "report2",
            "sender": "user2",
            "recipient": "user3",
            "body": "msg_body4",
        }),
        "history1": (ReportStatusHistory, {
            "report": "report1",
            "previous_status": ReportStatus.PENDING_APPROVAL,
            "new_status": ReportStatus.ASSIGNED,
            "note": "history_note1",
            "changed_by": "operator1",
        }),
        "history2": (ReportStatusHistory, {
            "report": "report1",
            "previous_status": ReportStatus.ASSIGNED,
            "new_status": ReportStatus.IN_PROGRESS,
            "note": "history_note2",
            "changed_by": "operator1",
        }),
        "history3": (ReportStatusHistory, {
            "report": "report2",
            "previous_status": ReportStatus.PENDING_APPROVAL,
            "new_status": ReportStatus.ASSIGNED,
            "note": "history_note3",
            "changed_by": "operator1",
        }),
        "notification1": (Notification, {
            "user": "user1",
            "report": "report1",
            "type": NotificationType.MESSAGE,
            "title": "report_notification1",
            "body": "notification_body1",
            "is_read": False,
        }),
        "notification2": (Notification, {
            "user": "user2",
            "report": "report1",
            "type": NotificationType.STATUS_CHANGE,
            "title": "report_notification2",
            "body": "notification_body2",
            "is_read": False,
        }),
        "notification3": (Notification, {
            "user": "user3",
            "report": "report2",
            "type": NotificationType.MESSAGE,
            "title": "report_notification3",
            "body": "notification_body3",
            "is_read": False,
        }),
    })

    @pytest.mark.parametrize(
        [
            "user",
            "username",
            "first_name",
            "last_name",
            "email_notifications_enabled",
            "profile_picture",
            "expected_exception",
        ],
        [
            ["user1", "new_username", None, None, None, None, None],
            ["user2", None, "new_first_name", None, None, None, None],
            ["user1", None, None, "new_last_name", None, None, None],
            ["user2", None, None, None, True, None, None],
            ["user1", "new_username", "new_first_name", "new_last_name", True, FileStorage(filename="profile_picture.jpg"), None],
            ["user2", None, None, None, None, FileStorage(filename="profile_picture.jpg"), None],
            ["user1", None, None, None, None, FileStorage(), None],
            ["user2", "  new_username  ", None, None, None, None, None],
            ["user1", None, "  new_first_name  ", None, None, None, None],
            ["user2", None, None, "  new_last_name  ", None, None, None],
            ["user1", "username2", None, None, None, None, ValidationError],
        ],
    )
    def test_update_profile(
        self,
        session,
        service,
        storage_service,
        user,
        username,
        first_name,
        last_name,
        email_notifications_enabled,
        profile_picture,
        expected_exception,
    ):
        self.TEST_USERS_DATA.setup_and_commit(session)
        user = self.TEST_USERS_DATA.get_by_id(user)

        if profile_picture and profile_picture.filename:
            storage_service.save.return_value = profile_picture.filename

        if expected_exception:
            with pytest.raises(expected_exception):
                service.update_profile(
                    user=user,
                    username=username,
                    first_name=first_name,
                    last_name=last_name,
                    email_notifications_enabled=email_notifications_enabled,
                    profile_picture=profile_picture,
                )
        else:
            updated = service.update_profile(
                user=user,
                username=username,
                first_name=first_name,
                last_name=last_name,
                email_notifications_enabled=email_notifications_enabled,
                profile_picture=profile_picture,
            )

            if username:
                assert updated.username == username.strip()
            if first_name:
                assert updated.first_name == first_name.strip()
            if last_name:
                assert updated.last_name == last_name.strip()
            if email_notifications_enabled is not None:
                assert updated.email_notifications_enabled == email_notifications_enabled
            if profile_picture and profile_picture.filename:
                assert updated.profile_picture_path == profile_picture.filename

    @pytest.mark.parametrize("to_delete", ["user1", "user2", "user3", "operator1"])
    def test_delete_account(self, session, service, to_delete):
        self.TEST_DELETE_ACCOUNT_DATA.setup_and_commit(session)
        user = self.TEST_DELETE_ACCOUNT_DATA.get_by_id(to_delete)

        service.delete_account(user)

        assert session.get(User, user.id) is None
        assert len(list(session.scalars(select(Report).where(Report.reporter_id == user.id)))) == 0
        assert len(list(session.scalars(select(ReportFollower).where(ReportFollower.user_id == user.id)))) == 0
        assert len(list(session.scalars(select(Message).where(or_(Message.recipient_id == user.id, Message.sender_id == user.id))))) == 0
        assert len(list(session.scalars(select(ReportStatusHistory).where(ReportStatusHistory.changed_by_id == user.id)))) == 0
        assert len(list(session.scalars(select(Notification).where(Notification.user_id == user.id)))) == 0
        assert len(list(session.scalars(select(EmailVerificationToken).where(EmailVerificationToken.user_id == user.id)))) == 0

    def test_list_users(self, session, service):
        self.TEST_USERS_DATA.setup_and_commit(session)

        expected_users = [
            self.TEST_USERS_DATA.get_by_id("user1"),
            self.TEST_USERS_DATA.get_by_id("user2"),
            self.TEST_USERS_DATA.get_by_id("user3"),
        ]

        result = service.list_users()

        assert len(result) == len(expected_users)
        assert set(result) == set(expected_users)

    @pytest.mark.parametrize(
        ["user_id", "expected_user", "expected_exception"],
        [
            [1, "user1", None],
            [2, "user2", None],
            [3, "user3", None],
            [4, None, NotFoundError],
        ],
    )
    def test_get_user(self, session, service, user_id, expected_user, expected_exception):
        self.TEST_USERS_DATA.setup_and_commit(session)

        if expected_exception:
            with pytest.raises(expected_exception):
                service.get_user(user_id)
        else:
            expected = self.TEST_USERS_DATA.get_by_id(expected_user)
            result = service.get_user(user_id)
            assert result.id == expected.id

    @pytest.mark.parametrize(
        ["payload", "expected_exception"],
        [
            [{
                "username": "username4",
                "email": "user4@mail.com",
                "first_name": "first_name4",
                "last_name": "last_name4",
                "password": "example_password",
                "role": "citizen",
            }, None],
            [{
                "username": "username4",
                "email": "user4@mail.com",
                "first_name": "first_name4",
                "last_name": "last_name4",
                "password": "example_password",
                "role": "operator",
                "category_id": 1,
            }, None],
            [{
                "username": "username4",
                "email": "user4@mail.com",
                "first_name": "first_name4",
                "last_name": "last_name4",
                "password": "example_password",
                "role": "admin",
            }, None],
            [{
                "username": "  username4  ",
                "email": "  user4@MAIL.com  ",
                "first_name": "  first_name4  ",
                "last_name": "  last_name4  ",
                "password": "example_password",
                "role": "citizen",
            }, None],
            [{"username": None, "email": "user4@mail.com", "first_name": "first_name4", "last_name": "last_name4", "password": "example_password", "role": "citizen"}, ValidationError],
            [{"username": "", "email": "user4@mail.com", "first_name": "first_name4", "last_name": "last_name4", "password": "example_password", "role": "citizen"}, ValidationError],
            [{"username": "username4", "email": None, "first_name": "first_name4", "last_name": "last_name4", "password": "example_password", "role": "citizen"}, ValidationError],
            [{"username": "username4", "email": "", "first_name": "first_name4", "last_name": "last_name4", "password": "example_password", "role": "citizen"}, ValidationError],
            [{"username": "username4", "email": "user4@mail.com", "first_name": None, "last_name": "last_name4", "password": "example_password", "role": "citizen"}, ValidationError],
            [{"username": "username4", "email": "user4@mail.com", "first_name": "", "last_name": "last_name4", "password": "example_password", "role": "citizen"}, ValidationError],
            [{"username": "username4", "email": "user4@mail.com", "first_name": "first_name4", "last_name": None, "password": "example_password", "role": "citizen"}, ValidationError],
            [{"username": "username4", "email": "user4@mail.com", "first_name": "first_name4", "last_name": "", "password": "example_password", "role": "citizen"}, ValidationError],
            [{"username": "username4", "email": "user4@mail.com", "first_name": "first_name4", "last_name": "last_name4", "password": None, "role": "citizen"}, ValidationError],
            [{"username": "username4", "email": "user4@mail.com", "first_name": "first_name4", "last_name": "last_name4", "password": "", "role": "citizen"}, ValidationError],
            [{"username": "username1", "email": "user4@mail.com", "first_name": "first_name4", "last_name": "last_name4", "password": "example_password", "role": "citizen"}, ValidationError],
            [{"username": "username4", "email": "user1@mail.com", "first_name": "first_name4", "last_name": "last_name4", "password": "example_password", "role": "citizen"}, ValidationError],
            [{"username": "username4", "email": "user4@mail.com", "first_name": "first_name4", "last_name": "last_name4", "password": "example_password", "role": "invalid_role"}, ValidationError],
            [{"username": "username4", "email": "user4@mail.com", "first_name": "first_name4", "last_name": "last_name4", "password": "example_password", "role": "operator"}, ValidationError],
            [{"username": "username4", "email": "user4@mail.com", "first_name": "first_name4", "last_name": "last_name4", "password": "example_password", "role": "operator", "category_id": "invalid_category_id"}, ValidationError],
            [{"username": "username4", "email": "user4@mail.com", "first_name": "first_name4", "last_name": "last_name4", "password": "example_password", "role": "operator", "category_id": 2}, ValidationError],
        ],
    )
    def test_create_user(self, session, service, payload, expected_exception):
        self.TEST_CREATE_USER_DATA.setup_and_commit(session)

        if expected_exception:
            with pytest.raises(expected_exception):
                service.create_user(payload)
        else:
            created = service.create_user(payload)

            assert created.username == payload["username"].strip()
            assert created.email == payload["email"].strip().lower()
            assert created.first_name == payload["first_name"].strip()
            assert created.last_name == payload["last_name"].strip()
            assert created.role == Role(payload["role"])

            if "category_id" in payload:
                assert created.category_id == payload["category_id"]

    @pytest.mark.parametrize(
        ["user_id", "payload", "expected_exception"],
        [
            [1, {
                "username": "new_username1",
                "email": "new_user@mail.com",
                "first_name": "new_first1",
                "last_name": "new_last1",
                "is_active": False,
                "email_notifications_enabled": False,
            }, None],
            [2, {
                "role": "operator",
                "category_id": 1,
            }, None],
            [4, {
                "category_id": 2,
            }, None],
            [3, {
                "username": "username2",
            }, ValidationError],
            [3, {
                "email": "user2@mail.com",
            }, ValidationError],
            [1, {
                "role": "invalid_role",
            }, ValidationError],
            [2, {
                "role": "operator",
            }, ValidationError],
            [5, {
                "username": "test_username",
            }, NotFoundError],
        ],
    )
    def test_update_user(self, session, service, user_id, payload, expected_exception):
        self.TEST_UPDATE_USER_DATA.setup_and_commit(session)

        if expected_exception:
            with pytest.raises(expected_exception):
                service.update_user(user_id, payload)
        else:
            updated = service.update_user(user_id, payload)

            for field in ["username", "email", "first_name", "last_name"]:
                if field in payload:
                    assert getattr(updated, field) == payload[field].strip()

            for field in ["is_active", "email_notifications_enabled"]:
                if field in payload:
                    assert getattr(updated, field) == payload[field]

            if "role" in payload:
                assert updated.role == Role(payload["role"])

            if "category_id" in payload:
                assert updated.category_id == payload["category_id"]

    @pytest.mark.implementation_bug(
        reason=(
            "create_user does not validate payload field types before using them. "
            "Non-string values may cause SQLAlchemy ProgrammingError or AttributeError "
            "instead of a domain-level ValidationError."
        )
    )
    @pytest.mark.parametrize(
        ["field", "invalid_value"],
        [
            ["username", {"invalid_value": None}],
            ["email", {"invalid_value": None}],
            ["first_name", {"invalid_value": None}],
            ["last_name", {"invalid_value": None}],
            ["password", {"invalid_value": None}],
        ],
    )
    def test_create_user_rejects_non_string_fields(
        self,
        session,
        service,
        field,
        invalid_value,
    ):
        self.TEST_CREATE_USER_DATA.setup_and_commit(session)

        payload = {
            "username": "username4",
            "email": "user4@mail.com",
            "first_name": "first_name4",
            "last_name": "last_name4",
            "password": "example_password",
            "role": "citizen",
        }

        payload[field] = invalid_value

        with pytest.raises(ValidationError):
            service.create_user(payload)

    @pytest.mark.implementation_bug(
        reason=(
            "update_user converts arbitrary non-empty strings to True with bool(...). "
            "Invalid boolean strings are accepted instead of raising ValidationError."
        )
    )
    @pytest.mark.parametrize(
        ["user_id", "payload"],
        [
            [3, {"is_active": "invalid_is_active"}],
            [4, {"email_notifications_enabled": "invalid_email_notifications_enabled"}],
        ],
    )
    def test_update_user_rejects_invalid_boolean_strings(
        self,
        session,
        service,
        user_id,
        payload,
    ):
        self.TEST_UPDATE_USER_DATA.setup_and_commit(session)

        with pytest.raises(ValidationError):
            service.update_user(user_id, payload)