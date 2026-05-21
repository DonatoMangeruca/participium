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
