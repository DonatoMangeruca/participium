from __future__ import annotations

import pytest
from unittest.mock import MagicMock

from participium.database import close_connection, create_all, get_session, open_connection
from participium.models.enums import Role, ReportStatus
from participium.models.user import User
from participium.models.category import Category
from participium.models.report import Report
from participium.services.messaging_service import MessagingService
from participium.core.exceptions import AuthorizationError, ValidationError

@pytest.fixture(scope="module")
def db_setup(monkeypatch_module):
    monkeypatch_module.setenv("DATABASE_URL", "sqlite+pysqlite:///:memory:")
    open_connection()
    create_all()
    yield
    close_connection()

@pytest.fixture
def monkeypatch_module():
    from _pytest.monkeypatch import MonkeyPatch
    mp = MonkeyPatch()
    yield mp
    mp.undo()

@pytest.fixture
def session(db_setup):
    session = get_session()
    yield session
    session.rollback()

def test_sender_name():
    # Test _sender_name static method
    user = MagicMock(spec=User)
    user.first_name = "Mario"
    user.last_name = "Rossi"
    assert MessagingService._sender_name(user) == "Mario Rossi"

    user.first_name = ""
    user.last_name = ""
    user.username = "mrossi"
    assert MessagingService._sender_name(user) == "mrossi"

def test_can_access_thread():
    service = MessagingService()
    
    # User is None
    assert service.can_access_thread(MagicMock(spec=Report), None) is False
    
    # Admin
    admin = MagicMock(spec=User)
    admin.role = Role.ADMIN
    assert service.can_access_thread(MagicMock(spec=Report), admin) is True
    
    # Operator - match category
    cat = Category(id=1, name="Test")
    op = MagicMock(spec=User)
    op.role = Role.OPERATOR
    op.category_id = 1
    report = MagicMock(spec=Report)
    report.category_id = 1
    assert service.can_access_thread(report, op) is True
    
    # Operator - mismatch category
    report.category_id = 2
    # Should be False unless they are the reporter
    report.reporter_id = 99
    op.id = 100
    assert service.can_access_thread(report, op) is False
    
    # Reporter
    citizen = MagicMock(spec=User)
    citizen.role = Role.CITIZEN
    citizen.id = 1
    report.reporter_id = 1
    assert service.can_access_thread(report, citizen) is True
    
    # Other user
    other = MagicMock(spec=User)
    other.role = Role.CITIZEN
    other.id = 2
    assert service.can_access_thread(report, other) is False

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
