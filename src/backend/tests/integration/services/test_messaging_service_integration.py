from __future__ import annotations

import pytest
from unittest.mock import MagicMock, Mock
from datetime import datetime

from tests.integration.fixtures import session, TestData
from participium.database import close_connection, create_all, get_session, open_connection
from participium.models.enums import Role, ReportStatus
from participium.models.user import User
from participium.models.category import Category
from participium.models.report import Report
from participium.models import Message, ReportStatusHistory
from participium.services import MessagingService, NotificationService
from participium.core.exceptions import AuthorizationError, ValidationError
from participium.repositories import ReportRepository, MessageRepository, NotificationRepository

class TestMessagingService:
    @pytest.fixture
    def report_repository(self, session):
        return ReportRepository(session)

    @pytest.fixture
    def message_repository(self, session):
        return MessageRepository(session)
    
    @pytest.fixture
    def notification_service(self):
        return Mock(spec=NotificationService)

    @pytest.fixture
    def service(self, session, report_repository, message_repository, notification_service):
        return MessagingService(
            session,
            report_repository,
            message_repository,
            notification_service
        )
    
    TEST_INPUT_DATA = TestData({
        "category1": (Category, {
            "id": 1,
            "name": "category_name1",
            "is_active": True
        }),
        "category2": (Category, {
            "id": 2,
            "name": "category_name2",
            "is_active": False
        }),
        "user1": (User, {
            "id": 1,
            "username": "username1",
            "email": "user1@mail.com",
            "first_name": "first_name1",
            "last_name": "last_name1",
            "password_hash": "pass_hash1",
            "role": Role.CITIZEN
        }),
        "user2": (User, {
            "id": 2,
            "username": "username2",
            "email": "user2@mail.com",
            "first_name": "first_name2",
            "last_name": "last_name2",
            "password_hash": "pass_hash2",
            "role": Role.OPERATOR,
            "category": "category1"
        }),
        "user3": (User, {
            "id": 3,
            "username": "username3",
            "email": "user3@mail.com",
            "first_name": "first_name3",
            "last_name": "last_name3",
            "password_hash": "pass_hash3",
            "role": Role.ADMIN
        }),
        "report1": (Report, {
            "id": 1,
            "title": "report_title",
            "description": "description",
            "category": "category1",
            "latitude": 10.0,
            "longitude": 10.0,
            "status": ReportStatus.RESOLVED,
            "created_at": datetime.fromisoformat("2000-01-01"),
            "reporter": "user1"
        }),
        "report2": (Report, {
            "id": 2,
            "title": "report_title",
            "description": "description",
            "category": "category2",
            "latitude": 10.0,
            "longitude": 10.0,
            "status": ReportStatus.IN_PROGRESS,
            "created_at": datetime.fromisoformat("2001-01-01"),
            "reporter": "user1"
        }),
        "report3": (Report, {
            "id": 3,
            "title": "report_title",
            "description": "description",
            "category": "category2",
            "latitude": 10.0,
            "longitude": 10.0,
            "status": ReportStatus.REJECTED,
            "created_at": datetime.fromisoformat("2002-01-01"),
            "reporter": "user2"
        }),
        "report4": (Report, {
            "id": 4,
            "title": "report_title",
            "description": "description",
            "category": "category1",
            "latitude": 10.0,
            "longitude": 10.0,
            "status": ReportStatus.PENDING_APPROVAL,
            "created_at": datetime.fromisoformat("2003-01-01"),
            "reporter": "user2"
        }),
        "report5": (Report, {
            "id": 5,
            "title": "report_title",
            "description": "description",
            "category": "category2",
            "latitude": 10.0,
            "longitude": 10.0,
            "status": ReportStatus.PENDING_APPROVAL,
            "created_at": datetime.fromisoformat("2004-01-01"),
            "reporter": "user1"
        }),
        "report6": (Report, {
            "id": 6,
            "title": "report_title",
            "description": "description",
            "category": "category2",
            "latitude": 10.0,
            "longitude": 10.0,
            "status": ReportStatus.PENDING_APPROVAL,
            "created_at": datetime.fromisoformat("2004-01-01"),
            "reporter": "user1"
        }),
        "message1": (Message, {
            "id": 1,
            "report": "report1",
            "sender": "user1",
            "recipient": "user2",
            "body": "msg_body"
        }),
        "message2": (Message, {
            "id": 2,
            "report": "report1",
            "sender": "user2",
            "recipient": "user1",
            "body": "msg_body"
        }),
        "message3": (Message, {
            "id": 3,
            "report": "report2",
            "sender": "user3",
            "recipient": "user2",
            "body": "msg_body"
        }),
        "message4": (Message, {
            "id": 4,
            "report": "report3",
            "sender": "user1",
            "recipient": "user2",
            "body": "msg_body"
        }),
        "history1": (ReportStatusHistory, {
            "report": "report1",
            "changed_by": "user2",
            "previous_status": ReportStatus.IN_PROGRESS,
            "new_status": ReportStatus.RESOLVED
        })
    })

    @pytest.mark.parametrize(
        ["report", "user", "expected_result"],
        [
            ["report1", None, False],
            ["report1", "user3", True],
            ["report1", "user2", True],
            ["report2", "user2", False],
            ["report1", "user1", True],
            ["report3", "user1", False]
        ]
    )
    def test_can_access_thread(
        self, service, session,
        report, user, expected_result
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        report = self.TEST_INPUT_DATA.get_by_id(report)
        user = self.TEST_INPUT_DATA.get_by_id(user)
        
        res = service.can_access_thread(report, user)
        assert res == expected_result

    @pytest.mark.parametrize(
        ["report", "user", "expected_messages", "expected_exception"],
        [
            ["report1", "user1", ["message1", "message2"], None],
            ["report3", "user1", [], AuthorizationError]
        ]
    )
    def test_list_messages(
        self, service, session,
        report, user, expected_messages, expected_exception
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        report = self.TEST_INPUT_DATA.get_by_id(report)
        user = self.TEST_INPUT_DATA.get_by_id(user)
        expected_messages = [self.TEST_INPUT_DATA.get_by_id(message) for message in expected_messages]

        if expected_exception:
            with pytest.raises(expected_exception):
                service.list_messages(report, user)
        else:
            res = service.list_messages(report, user)
            assert len(res) == len(expected_messages)
            for msg in res:
                assert msg in expected_messages
    
    @pytest.mark.parametrize(
        ["report", "sender", "body", "expected_exception", "expected_recipient"],
        [
            ["report1", "user1", "msg_body", None, "user2"],
            ["report1", "user2", "msg_body", None, "user1"],
            ["report1", "user3", "msg_body", None, "user1"],
            ["report1", "user1", "  ", ValidationError, "user2"],
            ["report6", "user1", "msg_body", ValidationError, None],
            ["report2", "user2", "msg_body", AuthorizationError, None],
            ["report3", "user1", "msg_body", AuthorizationError, None],
        ]
    )
    def test_send_message(
        self, service, session,
        report, sender, body, expected_exception, expected_recipient
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        report = self.TEST_INPUT_DATA.get_by_id(report)
        sender = self.TEST_INPUT_DATA.get_by_id(sender)
        expected_recipient = self.TEST_INPUT_DATA.get_by_id(expected_recipient)

        if expected_exception:
            with pytest.raises(expected_exception):
                service.send_message(report, sender, body)
        else:
            msg = service.send_message(report, sender, body)
            assert msg.report == report
            assert msg.sender == sender
            assert msg.recipient == expected_recipient
            assert msg.body == body
    
    def test_resolve_recipient(self):
        msg_repo = MagicMock()
        service = MessagingService(message_repository=msg_repo)

        reporter = MagicMock(spec=User)
        report = MagicMock(spec=Report)
        report.reporter = reporter
        report.id = 1
        report.status_history = []

        # Sender is staff (Admin) -> returns reporter
        admin = MagicMock(spec=User)
        admin.role = Role.ADMIN
        assert service._resolve_recipient(report, admin) == reporter

        # Sender is Citizen, no history -> returns None
        citizen = MagicMock(spec=User)
        citizen.role = Role.CITIZEN
        msg_repo.list_for_report.return_value = []
        assert service._resolve_recipient(report, citizen) is None

        # Sender is Citizen, message history exists but from a non-staff user
        citizen_user = MagicMock(spec=User)
        citizen_user.role = Role.CITIZEN
        msg_citizen = MagicMock()
        msg_citizen.sender = citizen_user
        msg_repo.list_for_report.return_value = [msg_citizen]
        # No status history either
        report.status_history = []
        assert service._resolve_recipient(report, citizen) is None

        # Sender is Citizen, message history exists from staff
        staff_user = MagicMock(spec=User)
        staff_user.role = Role.OPERATOR
        msg = MagicMock()
        msg.sender = staff_user
        msg_repo.list_for_report.return_value = [msg]
        assert service._resolve_recipient(report, citizen) == staff_user

        # Sender is Citizen, no message history but status history exists from staff
        msg_repo.list_for_report.return_value = []
        status_event = MagicMock()
        status_event.changed_by = staff_user
        report.status_history = [status_event]
        assert service._resolve_recipient(report, citizen) == staff_user

        # Sender is Citizen, status history exists but changed_by is None or not staff
        status_event.changed_by = None
        assert service._resolve_recipient(report, citizen) is None

        other_citizen = MagicMock(spec=User)
        other_citizen.role = Role.CITIZEN
        status_event.changed_by = other_citizen
        assert service._resolve_recipient(report, citizen) is None
"""
def test_resolve_recipient():
    msg_repo = MagicMock()
    service = MessagingService(message_repository=msg_repo)
    
    reporter = MagicMock(spec=User)
    report = MagicMock(spec=Report)
    report.reporter = reporter
    report.id = 1
    report.status_history = []
    
    # Sender is staff (Admin) -> returns reporter
    admin = MagicMock(spec=User)
    admin.role = Role.ADMIN
    assert service._resolve_recipient(report, admin) == reporter
    
    # Sender is Citizen, no history -> returns None
    citizen = MagicMock(spec=User)
    citizen.role = Role.CITIZEN
    msg_repo.list_for_report.return_value = []
    assert service._resolve_recipient(report, citizen) is None
    
    # Sender is Citizen, message history exists but from a non-staff user
    citizen_user = MagicMock(spec=User)
    citizen_user.role = Role.CITIZEN
    msg_citizen = MagicMock()
    msg_citizen.sender = citizen_user
    msg_repo.list_for_report.return_value = [msg_citizen]
    # No status history either
    report.status_history = []
    assert service._resolve_recipient(report, citizen) is None

    # Sender is Citizen, message history exists from staff
    staff_user = MagicMock(spec=User)
    staff_user.role = Role.OPERATOR
    msg = MagicMock()
    msg.sender = staff_user
    msg_repo.list_for_report.return_value = [msg]
    assert service._resolve_recipient(report, citizen) == staff_user

    # Sender is Citizen, no message history but status history exists from staff
    msg_repo.list_for_report.return_value = []
    status_event = MagicMock()
    status_event.changed_by = staff_user
    report.status_history = [status_event]
    assert service._resolve_recipient(report, citizen) == staff_user
    
    # Sender is Citizen, status history exists but changed_by is None or not staff
    status_event.changed_by = None
    assert service._resolve_recipient(report, citizen) is None
    
    other_citizen = MagicMock(spec=User)
    other_citizen.role = Role.CITIZEN
    status_event.changed_by = other_citizen
    assert service._resolve_recipient(report, citizen) is None

def test_ensure_access():
    service = MessagingService()
    report = MagicMock(spec=Report)
    report.reporter_id = 1
    
    user = MagicMock(spec=User)
    user.id = 1
    user.role = Role.CITIZEN
    
    # Should not raise
    service._ensure_access(report, user)
    
    # Should raise AuthorizationError
    user.id = 2
    with pytest.raises(AuthorizationError):
        service._ensure_access(report, user)

def test_list_messages():
    msg_repo = MagicMock()
    service = MessagingService(message_repository=msg_repo)
    
    report = MagicMock(spec=Report)
    report.reporter_id = 1
    user = MagicMock(spec=User)
    user.id = 1
    user.role = Role.CITIZEN
    
    msg_repo.list_for_report.return_value = ["msg1", "msg2"]
    
    assert service.list_messages(report, user) == ["msg1", "msg2"]
    msg_repo.list_for_report.assert_called_with(report.id)

def test_send_message_success():
    msg_repo = MagicMock()
    notif_service = MagicMock()
    session = MagicMock()
    service = MessagingService(
        session=session,
        message_repository=msg_repo,
        notification_service=notif_service
    )
    
    reporter = MagicMock(spec=User)
    reporter.id = 1
    report = MagicMock(spec=Report)
    report.id = 10
    report.reporter = reporter
    
    staff = MagicMock(spec=User)
    staff.id = 5
    staff.role = Role.ADMIN
    staff.first_name = "Admin"
    staff.last_name = "User"
    
    # Act
    message = service.send_message(report, staff, "  Hello World  ")
    
    # Assert
    assert message.body == "Hello World"
    assert message.report_id == 10
    assert message.sender_id == 5
    assert message.recipient_id == 1
    
    msg_repo.add.assert_called_once()
    notif_service.notify_new_message.assert_called_once_with(
        recipient=reporter,
        report=report,
        sender_name="Admin User",
        body="Hello World"
    )
    session.commit.assert_called_once()

def test_send_message_validation_errors():
    service = MessagingService()
    report = MagicMock(spec=Report)
    report.reporter_id = 1
    sender = MagicMock(spec=User)
    sender.id = 1
    sender.role = Role.CITIZEN
    
    # Empty body
    with pytest.raises(ValidationError, match="cannot be empty"):
        service.send_message(report, sender, "   ")
        
    # No recipient resolved
    service._resolve_recipient = MagicMock(return_value=None)
    with pytest.raises(ValidationError, match="No recipient available"):
        service.send_message(report, sender, "Hello")
"""