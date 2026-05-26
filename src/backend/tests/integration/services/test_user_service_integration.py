import pytest
from tests.integration.fixtures import session, TestData
from unittest.mock import patch, Mock
from datetime import datetime
from sqlalchemy import select, or_

from werkzeug.datastructures import FileStorage
from participium.models.user import User
from participium.models.category import Category
from participium.models.report import Report, ReportFollower, ReportStatusHistory
from participium.models.message import Message
from participium.models.notification import Notification
from participium.models.enums import ReportStatus, Role, NotificationType
from participium.models.token import EmailVerificationToken
from participium.core.exceptions import ValidationError, NotFoundError
from participium.core.security import hash_password

from participium.repositories.user_repository import UserRepository
from participium.repositories.category_repository import CategoryRepository
from participium.repositories.token_repository import TokenRepository
from participium.repositories.notification_repository import NotificationRepository

from participium.services.storage_service import StorageService
from participium.services.user_service import UserService

class TestUserService:
    @pytest.fixture(autouse=True)
    def storage_service(self):
        mock = Mock(spec=StorageService)
        patcher = patch("participium.services.storage_service.StorageService", new=mock)
        patcher.start()
        yield mock
        patcher.stop()
    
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
    def service(
        self,
        session,
        user_repository,
        category_repository,
        token_repository,
        notification_repository,
        storage_service
    ):
        return UserService(
            session,
            user_repository,
            category_repository,
            token_repository,
            notification_repository,
            storage_service
        )
    
    TEST_UPDATE_PROFILE_DATA = TestData({
        "user1": (User, {
            "username": "username1",
            "email": "user1@mail.com",
            "first_name": "first_name1",
            "last_name": "last_name1",
            "password_hash": "pass_hash1",
            "email_notifications_enabled": False,
            "profile_picture_path": "images/profile_picture1.jpg"
        }),
        "user2": (User, {
            "username": "username2",
            "email": "user2@mail.com",
            "first_name": "first_name2",
            "last_name": "last_name2",
            "password_hash": "pass_hash2",
            "email_notifications_enabled": True,
            "profile_picture_path": "images/profile_picture2.jpg"
        })
    })

    @pytest.mark.parametrize(
        [
            "input_data", "user", "username",
            "first_name", "last_name", "email_notifications_enabled",
            "profile_picture", "expected_exception"
        ],
        [
            [TEST_UPDATE_PROFILE_DATA, "user1", "new_username", None, None, None, None, False],
            [TEST_UPDATE_PROFILE_DATA, "user2", None, "new_first_name", None, None, None, False],
            [TEST_UPDATE_PROFILE_DATA, "user1", None, None, "new_last_name", None, None, False],
            [TEST_UPDATE_PROFILE_DATA, "user2", None, None, None, True, None, False],
            [TEST_UPDATE_PROFILE_DATA, "user1", "new_username", "new_first_name", "new_last_name", True, FileStorage(filename="profile_picture.jpg"), False],
            [TEST_UPDATE_PROFILE_DATA, "user2", None, None, None, None, FileStorage(filename="profile_picture.jpg"), False],
            [TEST_UPDATE_PROFILE_DATA, "user1", None, None, None, None, FileStorage(), False],
            [TEST_UPDATE_PROFILE_DATA, "user2", "  new_username  ", None, None, None, None, False],
            [TEST_UPDATE_PROFILE_DATA, "user1", None, "  new_first_name  ", None, None, None, False],
            [TEST_UPDATE_PROFILE_DATA, "user2", None, None, "  new_last_name  ", None, None, False],
            [TEST_UPDATE_PROFILE_DATA, "user1", "username2", None, None, None, None, True],
        ]
    )
    def test_update_profile(
        self, session, service, storage_service, input_data,
        user, username, first_name, last_name, email_notifications_enabled, profile_picture, expected_exception
    ):
        input_data.setup_and_commit(session)
        user = input_data.get_by_id(user)
        if profile_picture: storage_service.save.return_value = profile_picture.filename
        if expected_exception:
            with pytest.raises(ValidationError):
                service.update_profile(
                    user=user,
                    username=username,
                    first_name=first_name,
                    last_name=last_name,
                    email_notifications_enabled=email_notifications_enabled,
                    profile_picture=profile_picture
                )
        else:
            updated = service.update_profile(
                user=user,
                username=username,
                first_name=first_name,
                last_name=last_name,
                email_notifications_enabled=email_notifications_enabled,
                profile_picture=profile_picture
            )
            if username: assert username.strip() == updated.username
            if first_name: assert first_name.strip() == updated.first_name
            if last_name: assert last_name.strip() == updated.last_name
            if email_notifications_enabled is not None:
                assert email_notifications_enabled == updated.email_notifications_enabled
            if profile_picture: assert profile_picture.filename == updated.profile_picture_path
    
    TEST_DELETE_ACCOUNT_DATA = TestData({
        "user1": (User, {
            "username": "username1",
            "email": "user1@mail.com",
            "first_name": "first_name1",
            "last_name": "last_name1",
            "password_hash": "pass_hash1",
            "email_notifications_enabled": False,
            "profile_picture_path": "images/profile_picture1.jpg"
        }),
        "user2": (User, {
            "username": "username2",
            "email": "user2@mail.com",
            "first_name": "first_name2",
            "last_name": "last_name2",
            "password_hash": "pass_hash2",
            "email_notifications_enabled": True,
            "profile_picture_path": "images/profile_picture2.jpg"
        }),
        "user3": (User, {
            "username": "username3",
            "email": "user3@mail.com",
            "first_name": "first_name3",
            "last_name": "last_name3",
            "password_hash": "pass_hash3",
            "email_notifications_enabled": True,
            "profile_picture_path": "images/profile_picture3.jpg"
        }),
        "token1": (EmailVerificationToken, {
            "user": "user1",
            "token": "user_token1",
            "expires_at": datetime.fromisoformat("2020-01-01")
        }),
        "token2": (EmailVerificationToken, {
            "user": "user2",
            "token": "user_token2",
            "expires_at": datetime.fromisoformat("2010-05-02")
        }),
        "token3": (EmailVerificationToken, {
            "user": "user3",
            "token": "user_token3",
            "expires_at": datetime.fromisoformat("2016-12-12")
        }),
        "operator1": (User, {
            "username": "operator_username1",
            "email": "operator1@mail.com",
            "first_name": "operator_first1",
            "last_name": "operator_last1",
            "password_hash": "operator_hash1",
            "email_notifications_enabled": False,
            "role": Role.OPERATOR
        }),
        "category1": (Category, {
            "name": "category_name1",
            "is_active": True
        }),
        "category2": (Category, {
            "name": "category_name2",
            "is_active": True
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
            "category": "category1"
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
            "category": "category2"
        }),
        "report_follower1": (ReportFollower, {
            "report": "report1",
            "user": "user2"
        }),
        "report_follower2": (ReportFollower, {
            "report": "report1",
            "user": "user3"
        }),
        "report_follower3": (ReportFollower, {
            "report": "report2",
            "user": "user1"
        }),
        "message1": (Message, {
            "report": "report1",
            "sender": "user1",
            "recipient": "user2",
            "body": "msg_body1"
        }),
        "message2": (Message, {
            "report": "report1",
            "sender": "user1",
            "recipient": "user3",
            "body": "msg_body2"
        }),
        "message3": (Message, {
            "report": "report2",
            "sender": "user2",
            "recipient": "user1",
            "body": "msg_body3"
        }),
        "message4": (Message, {
            "report": "report2",
            "sender": "user2",
            "recipient": "user3",
            "body": "msg_body4"
        }),
        "history1": (ReportStatusHistory, {
            "report": "report1",
            "previous_status": ReportStatus.PENDING_APPROVAL,
            "new_status": ReportStatus.ASSIGNED,
            "note": "history_note1",
            "changed_by": "operator1"
        }),
        "history2": (ReportStatusHistory, {
            "report": "report1",
            "previous_status": ReportStatus.ASSIGNED,
            "new_status": ReportStatus.IN_PROGRESS,
            "note": "history_note2",
            "changed_by": "operator1"
        }),
        "history3": (ReportStatusHistory, {
            "report": "report2",
            "previous_status": ReportStatus.PENDING_APPROVAL,
            "new_status": ReportStatus.ASSIGNED,
            "note": "history_note3",
            "changed_by": "operator1"
        }),
        "notification1": (Notification, {
            "user": "user1",
            "report": "report1",
            "type": NotificationType.MESSAGE,
            "title": "report_notification1",
            "body": "notification_body1",
            "is_read": False
        }),
        "notification2": (Notification, {
            "user": "user2",
            "report": "report1",
            "type": NotificationType.STATUS_CHANGE,
            "title": "report_notification2",
            "body": "notification_body2",
            "is_read": False
        }),
        "notification3": (Notification, {
            "user": "user3",
            "report": "report2",
            "type": NotificationType.MESSAGE,
            "title": "report_notification3",
            "body": "notification_body3",
            "is_read": False
        })
    })    

    def _assert_equal(self, lst, test_list):
        assert len(lst) == len(test_list)
        for e in lst:
            assert e in test_list
    
    @pytest.mark.parametrize(
        [
            "input_data",
            "to_delete",
        ],
        [
            [
                TEST_DELETE_ACCOUNT_DATA,
                "user1",
            ],
            [
                TEST_DELETE_ACCOUNT_DATA,
                "user2"
            ],
            [
                TEST_DELETE_ACCOUNT_DATA,
                "user3"
            ],
            [
                TEST_DELETE_ACCOUNT_DATA,
                "operator1"
            ]
        ]
    )
    def test_delete_account(self, session, service, input_data, to_delete):
        input_data.setup_and_commit(session)
        user = input_data.get_by_id(to_delete)
        service.delete_account(user)

        removed = session.get(User, user.id)
        assert removed is None
        assert len(list(session.scalars(select(Report).where(Report.reporter_id == user.id)))) == 0
        assert len(list(session.scalars(select(ReportFollower).where(ReportFollower.user_id == user.id)))) == 0
        assert len(list(session.scalars(select(Message).where(or_(Message.recipient_id == user.id, Message.sender_id == user.id))))) == 0
        assert len(list(session.scalars(select(ReportStatusHistory).where(ReportStatusHistory.changed_by_id == user.id)))) == 0
        assert len(list(session.scalars(select(Notification).where(Notification.user_id == user.id)))) == 0
        assert len(list(session.scalars(select(EmailVerificationToken).where(EmailVerificationToken.user_id == user.id)))) == 0
    
    TEST_LIST_USERS_DATA = TestData({
        "user1": (User, {
            "username": "username1",
            "email": "user1@mail.com",
            "first_name": "first_name1",
            "last_name": "last_name1",
            "password_hash": "pass_hash1",
            "email_notifications_enabled": False,
            "profile_picture_path": "images/profile_picture1.jpg"
        }),
        "user2": (User, {
            "username": "username2",
            "email": "user2@mail.com",
            "first_name": "first_name2",
            "last_name": "last_name2",
            "password_hash": "pass_hash2",
            "email_notifications_enabled": True,
            "profile_picture_path": "images/profile_picture2.jpg"
        }),
        "user3": (User, {
            "username": "username3",
            "email": "user3@mail.com",
            "first_name": "first_name3",
            "last_name": "last_name3",
            "password_hash": "pass_hash3",
            "email_notifications_enabled": True,
            "profile_picture_path": "images/profile_picture3.jpg"
        }),
    })

    @pytest.mark.parametrize(
        ["input_data", "expected_users"],
        [[TEST_LIST_USERS_DATA, ["user1", "user2", "user3"]]]
    )
    def test_list_users(self, session, service, input_data, expected_users):
        input_data.setup_and_commit(session)
        users = [input_data.get_by_id(user) for user in expected_users]
        res = service.list_users()
        assert len(res) == len(users)
        for user in res:
            assert user in users
    
    TEST_GET_USER = TestData({
        "user1": (User, {
            "id": 1,
            "username": "username1",
            "email": "user1@mail.com",
            "first_name": "first_name1",
            "last_name": "last_name1",
            "password_hash": "pass_hash1",
            "email_notifications_enabled": False,
            "profile_picture_path": "images/profile_picture1.jpg"
        }),
        "user2": (User, {
            "id": 2,
            "username": "username2",
            "email": "user2@mail.com",
            "first_name": "first_name2",
            "last_name": "last_name2",
            "password_hash": "pass_hash2",
            "email_notifications_enabled": True,
            "profile_picture_path": "images/profile_picture2.jpg"
        }),
        "user3": (User, {
            "id": 3,
            "username": "username3",
            "email": "user3@mail.com",
            "first_name": "first_name3",
            "last_name": "last_name3",
            "password_hash": "pass_hash3",
            "email_notifications_enabled": True,
            "profile_picture_path": "images/profile_picture3.jpg"
        }),
    })

    @pytest.mark.parametrize(
        ["input_data", "user_id", "expected_user"],
        [
            [TEST_GET_USER, 1, "user1"],
            [TEST_GET_USER, 2, "user2"],
            [TEST_GET_USER, 3, "user3"],
            [TEST_GET_USER, 4, None]
        ]
    )
    def test_get_user(self, session, service, input_data, user_id, expected_user):
        input_data.setup_and_commit(session)
        if expected_user:
            user = input_data.get_by_id(expected_user)
            retrieved = service.get_user(user_id)
            assert retrieved.id == user.id
        else:
            with pytest.raises(NotFoundError):
                service.get_user(user_id)

    TEST_CREATE_USER_DATA = TestData({
        "category1": (Category, {
            "id": 1,
            "name": "category_name1",
            "is_active": True
        }),
        "user1": (User, {
            "username": "username1",
            "email": "user1@mail.com",
            "first_name": "first_name1",
            "last_name": "last_name1",
            "password_hash": "pass_hash1",
            "email_notifications_enabled": False,
            "profile_picture_path": "images/profile_picture1.jpg"
        }),
        "user2": (User, {
            "username": "username2",
            "email": "user2@mail.com",
            "first_name": "first_name2",
            "last_name": "last_name2",
            "password_hash": "pass_hash2",
            "email_notifications_enabled": True,
            "profile_picture_path": "images/profile_picture2.jpg"
        }),
        "user3": (User, {
            "username": "username3",
            "email": "user3@mail.com",
            "first_name": "first_name3",
            "last_name": "last_name3",
            "password_hash": "pass_hash3",
            "email_notifications_enabled": True,
            "profile_picture_path": "images/profile_picture3.jpg"
        }),
    })

    @pytest.mark.parametrize(
        ["input_data", "payload", "expected_exception"],
        [
            [
                TEST_CREATE_USER_DATA,
                {
                    "username": "username4",
                    "email": "user4@mail.com",
                    "first_name": "first_name4",
                    "last_name": "last_name4",
                    "password": "example_password",
                    "role": "citizen"
                },
                None,   
            ],
            [
                TEST_CREATE_USER_DATA,
                {
                    "username": "username4",
                    "email": "user4@mail.com",
                    "first_name": "first_name4",
                    "last_name": "last_name4",
                    "password": "example_password",
                    "role": "operator",
                    "category_id": 1
                },
                None,
            ],
            [
                TEST_CREATE_USER_DATA,
                {
                    "username": "username4",
                    "email": "user4@mail.com",
                    "first_name": "first_name4",
                    "last_name": "last_name4",
                    "password": "example_password",
                    "role": "admin"
                },
                None,   
            ],
            [
                TEST_CREATE_USER_DATA,
                {
                    "username": "  username4  ",
                    "email": "  user4@MAIL.com  ",
                    "first_name": "  first_name4  ",
                    "last_name": "  last_name4  ",
                    "password": "example_password",
                    "role": "citizen"
                },
                None,
            ],
            [
                TEST_CREATE_USER_DATA,
                {
                    "username": None,
                    "email": "user4@mail.com",
                    "first_name": "first_name4",
                    "last_name": "last_name4",
                    "password": "example_password",
                    "role": "citizen"
                },
                ValidationError,   
            ],
            [
                TEST_CREATE_USER_DATA,
                {
                    "username": "",
                    "email": "user4@mail.com",
                    "first_name": "first_name4",
                    "last_name": "last_name4",
                    "password": "example_password",
                    "role": "citizen"
                },
                ValidationError,   
            ],
            [
                TEST_CREATE_USER_DATA,
                {
                    "username": {"invalid_value": None},
                    "email": "user4@mail.com",
                    "first_name": "first_name4",
                    "last_name": "last_name4",
                    "password": "example_password",
                    "role": "citizen"
                },
                ValidationError,
            ],
            [
                TEST_CREATE_USER_DATA,
                {
                    "username": "username4",
                    "email": None,
                    "first_name": "first_name4",
                    "last_name": "last_name4",
                    "password": "example_password",
                    "role": "citizen"
                },
                ValidationError,   
            ],
            [
                TEST_CREATE_USER_DATA,
                {
                    "username": "username4",
                    "email": "",
                    "first_name": "first_name4",
                    "last_name": "last_name4",
                    "password": "example_password",
                    "role": "citizen"
                },
                ValidationError,   
            ],
            [
                TEST_CREATE_USER_DATA,
                {
                    "username": "username4",
                    "email": {"invalid_value": None},
                    "first_name": "first_name4",
                    "last_name": "last_name4",
                    "password": "example_password",
                    "role": "citizen"
                },
                ValidationError,   
            ],
            [
                TEST_CREATE_USER_DATA,
                {
                    "username": "username4",
                    "email": "user4@mail.com",
                    "first_name": None,
                    "last_name": "last_name4",
                    "password": "example_password",
                    "role": "citizen"
                },
                ValidationError,   
            ],
            [
                TEST_CREATE_USER_DATA,
                {
                    "username": "username4",
                    "email": "user4@mail.com",
                    "first_name": "",
                    "last_name": "last_name4",
                    "password": "example_password",
                    "role": "citizen"
                },
                ValidationError,   
            ],
            [
                TEST_CREATE_USER_DATA,
                {
                    "username": "username4",
                    "email": "user4@mail.com",
                    "first_name": {"invalid_value": None},
                    "last_name": "last_name4",
                    "password": "example_password",
                    "role": "citizen"
                },
                ValidationError,   
            ],
            [
                TEST_CREATE_USER_DATA,
                {
                    "username": "username4",
                    "email": "user4@mail.com",
                    "first_name": "first_name4",
                    "last_name": None,
                    "password": "example_password",
                    "role": "citizen"
                },
                ValidationError,   
            ],
            [
                TEST_CREATE_USER_DATA,
                {
                    "username": "username4",
                    "email": "user4@mail.com",
                    "first_name": "first_name4",
                    "last_name": "",
                    "password": "example_password",
                    "role": "citizen"
                },
                ValidationError,   
            ],
            [
                TEST_CREATE_USER_DATA,
                {
                    "username": "username4",
                    "email": "user4@mail.com",
                    "first_name": "first_name4",
                    "last_name": {"invalid_value": None},
                    "password": "example_password",
                    "role": "citizen"
                },
                ValidationError,   
            ],
            [
                TEST_CREATE_USER_DATA,
                {
                    "username": "username4",
                    "email": "user4@mail.com",
                    "first_name": "first_name4",
                    "last_name": "last_name4",
                    "password": None,
                    "role": "citizen"
                },
                ValidationError,
            ],
            [
                TEST_CREATE_USER_DATA,
                {
                    "username": "username4",
                    "email": "user4@mail.com",
                    "first_name": "first_name4",
                    "last_name": "last_name4",
                    "password": "",
                    "role": "citizen"
                },
                ValidationError,
            ],
            [
                TEST_CREATE_USER_DATA,
                {
                    "username": "username4",
                    "email": "user4@mail.com",
                    "first_name": "first_name4",
                    "last_name": "last_name4",
                    "password": {"invalid_value": None},
                    "role": "citizen"
                },
                ValidationError,
            ],
            [
                TEST_CREATE_USER_DATA,
                {
                    "username": "username1",
                    "email": "user4@mail.com",
                    "first_name": "first_name4",
                    "last_name": "last_name4",
                    "password": "example_password",
                    "role": "citizen"
                },
                ValidationError,   
            ],
            [
                TEST_CREATE_USER_DATA,
                {
                    "username": "username4",
                    "email": "user1@mail.com",
                    "first_name": "first_name4",
                    "last_name": "last_name4",
                    "password": "example_password",
                    "role": "citizen"
                },
                ValidationError,   
            ],
            [
                TEST_CREATE_USER_DATA,
                {
                    "username": "username4",
                    "email": "user4@mail.com",
                    "first_name": "first_name4",
                    "last_name": "last_name4",
                    "password": "example_password",
                    "role": "invalid_role"
                },
                ValidationError,   
            ],
            [
                TEST_CREATE_USER_DATA,
                {
                    "username": "username4",
                    "email": "user4@mail.com",
                    "first_name": "first_name4",
                    "last_name": "last_name4",
                    "password": "example_password",
                    "role": "operator"
                },
                ValidationError,   
            ],
            [
                TEST_CREATE_USER_DATA,
                {
                    "username": "username4",
                    "email": "user4@mail.com",
                    "first_name": "first_name4",
                    "last_name": "last_name4",
                    "password": "example_password",
                    "role": "operator",
                    "category_id": "invalid_category_id"
                },
                ValidationError,   
            ],
            [
                TEST_CREATE_USER_DATA,
                {
                    "username": "username4",
                    "email": "user4@mail.com",
                    "first_name": "first_name4",
                    "last_name": "last_name4",
                    "password": "example_password",
                    "role": "operator",
                    "category_id": 2
                },
                ValidationError,   
            ],
        ]
    )
    def test_create_user(self, session, service, input_data, payload, expected_exception):
        input_data.setup_and_commit(session)
        if expected_exception:
            with pytest.raises(expected_exception):
                service.create_user(payload)
        else:
            created = service.create_user(payload)
            assert created.username == payload["username"].strip()
            assert created.email == payload["email"].strip().lower()
            assert created.first_name == payload["first_name"].strip()
            assert created.last_name == payload["last_name"].strip()
            if "category_id" in payload: assert created.category_id == payload["category_id"]
            assert created.role == Role(payload["role"])

    TEST_UPDATE_PROFILE_DATA = TestData({
        "category1": (Category, {
            "id": 1,
            "name": "category_name1",
            "is_active": True
        }),
        "category2": (Category, {
            "id": 2,
            "name": "category_name2",
            "is_active": True
        }),
        "user1": (User, {
            "id": 1,
            "username": "username1",
            "email": "user1@mail.com",
            "first_name": "first_name1",
            "last_name": "last_name1",
            "password_hash": "pass_hash1",
            "email_notifications_enabled": False,
            "profile_picture_path": "images/profile_picture1.jpg"
        }),
        "user2": (User, {
            "id": 2,
            "username": "username2",
            "email": "user2@mail.com",
            "first_name": "first_name2",
            "last_name": "last_name2",
            "password_hash": "pass_hash2",
            "email_notifications_enabled": True,
            "profile_picture_path": "images/profile_picture2.jpg"
        }),
        "user3": (User, {
            "id": 3,
            "username": "username3",
            "email": "user3@mail.com",
            "first_name": "first_name3",
            "last_name": "last_name3",
            "password_hash": "pass_hash3",
            "email_notifications_enabled": True,
            "profile_picture_path": "images/profile_picture3.jpg"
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
            "category": "category1"
        })
    })

    @pytest.mark.parametrize(
        ["input_data", "user_id", "payload", "expected_exception"],
        [
            [
                TEST_UPDATE_PROFILE_DATA,
                1,
                {
                    "username": "new_username1",
                    "email": "new_user@mail.com",
                    "first_name": "new_first1",
                    "last_name": "new_last1",
                    "is_active": "false",
                    "email_notifications_enabled": "false"
                },
                None
            ],
            [
                TEST_UPDATE_PROFILE_DATA,
                2,
                {
                    "role": "operator",
                    "category_id": 1
                },
                None
            ],
            [
                TEST_UPDATE_PROFILE_DATA,
                4,
                {
                    "category_id": 2
                },
                None
            ],
            [
                TEST_UPDATE_PROFILE_DATA,
                3,
                {
                    "username": "username2"
                },
                ValidationError
            ],
            [
                TEST_UPDATE_PROFILE_DATA,
                3,
                {
                    "email": "user2@mail.com"
                },
                ValidationError
            ],
            [
                TEST_UPDATE_PROFILE_DATA,
                1,
                {
                    "role": "invalid_role"
                },
                ValidationError
            ],
            [
                TEST_UPDATE_PROFILE_DATA,
                2,
                {
                    "role": "operator"
                },
                ValidationError
            ],
            [
                TEST_UPDATE_PROFILE_DATA,
                3,
                {
                    "is_active": "invalid_is_active"
                },
                ValidationError
            ],
            [
                TEST_UPDATE_PROFILE_DATA,
                4,
                {
                    "email_notifications_enabled": "invalid_email_notifications_enabled"
                },
                ValidationError
            ],
            [
                TEST_UPDATE_PROFILE_DATA,
                5,
                {
                    "username": "test_username"
                },
                NotFoundError
            ]
        ]
    )
    def test_update_user(self, session, service, input_data, user_id, payload, expected_exception):
        input_data.setup_and_commit(session)
        if expected_exception:
            with pytest.raises(expected_exception):
                service.update_user(user_id, payload)
        else:
            updated = service.update_user(user_id, payload)
            str_fields = ["username", "email", "first_name", "last_name"]
            bool_fields = ["is_active", "email_notifications_enabled"]
            for str_field in str_fields:
                if str_field in payload:
                    assert getattr(updated, str_field) == payload[str_field].strip()
            for bool_field in bool_fields:
                if bool_field in payload:
                    assert getattr(updated, bool_field) == bool(payload[bool_field])
            if "role" in payload:
                assert updated.role == Role(payload["role"])
            if "category_id" in payload:
                assert updated.category_id == payload["category_id"] 