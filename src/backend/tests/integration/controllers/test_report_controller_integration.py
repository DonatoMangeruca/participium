from __future__ import annotations

import pytest
from unittest.mock import MagicMock
from io import BytesIO
from werkzeug.datastructures import FileStorage
from datetime import datetime

from tests.integration.fixtures import session
from participium.models.user import User
from participium.models.category import Category
from participium.models.report import Report
from participium.models.message import Message
from participium.models.enums import Role, ReportStatus
from participium.repositories.report_repository import ReportRepository
from participium.repositories.category_repository import CategoryRepository
from participium.repositories.message_repository import MessageRepository
from participium.repositories.notification_repository import NotificationRepository
from participium.repositories.user_repository import UserRepository
from participium.services.report_service import ReportService
from participium.services.messaging_service import MessagingService
from participium.services.notification_service import NotificationService
from participium.controllers.report_controller import ReportController

@pytest.fixture
def report_controller(session):
    report_repo = ReportRepository(session)
    category_repo = CategoryRepository(session)
    message_repo = MessageRepository(session)
    notification_repo = NotificationRepository(session)
    
    mock_storage = MagicMock()
    mock_storage.save.return_value = "photo.jpg"
    
    mock_email_gateway = MagicMock()
    
    notification_service = NotificationService(
        session=session,
        notification_repository=notification_repo,
        email_gateway=mock_email_gateway
    )
    
    report_service = ReportService(
        session=session,
        report_repository=report_repo,
        category_repository=category_repo,
        storage_service=mock_storage,
        notification_service=notification_service
    )
    
    messaging_service = MessagingService(
        session=session,
        report_repository=report_repo,
        message_repository=message_repo,
        notification_service=notification_service
    )
    
    return ReportController(report_service, messaging_service, notification_service)

@pytest.mark.integration
def test_list_public_reports(report_controller, session):
    cat = Category(name="Public")
    session.add(cat)
    session.commit()
    
    r1 = Report(title="T1", description="D", latitude=0, longitude=0, category_id=cat.id, status=ReportStatus.RESOLVED)
    r2 = Report(title="T2", description="D", latitude=0, longitude=0, category_id=cat.id, status=ReportStatus.PENDING_APPROVAL)
    session.add_all([r1, r2])
    session.commit()
    
    reports = report_controller.list_public_reports(category_id=cat.id, sort="asc")
    assert len(reports) == 1
    assert reports[0].id == r1.id

@pytest.mark.integration
def test_list_user_reports(report_controller, session):
    user = User(username="u", first_name="F", last_name="L", email="e@ex.com", password_hash="h")
    cat = Category(name="Cat")
    session.add_all([user, cat])
    session.flush()
    
    r = Report(title="T", description="D", latitude=0, longitude=0, category_id=cat.id, reporter_id=user.id)
    session.add(r)
    session.commit()
    
    reports = report_controller.list_user_reports(user)
    assert len(reports) == 1
    assert reports[0].id == r.id

@pytest.mark.integration
def test_build_detail_context(report_controller, session):
    user = User(username="u", first_name="F", last_name="L", email="e@ex.com", password_hash="h", role=Role.ADMIN)
    cat = Category(name="Cat")
    session.add_all([user, cat])
    session.flush()
    
    r = Report(title="T", description="D", latitude=0, longitude=0, category_id=cat.id, status=ReportStatus.RESOLVED)
    session.add(r)
    session.commit()
    
    # Case: Admin can access messages
    context = report_controller.build_detail_context(r.id, user)
    assert context.report.id == r.id
    assert context.can_access_messages is True
    
    # Case: No user (anonymous access to public report)
    context_anon = report_controller.build_detail_context(r.id, None)
    assert context_anon.can_access_messages is False

@pytest.mark.integration
def test_create_report(report_controller, session):
    user = User(username="u", first_name="F", last_name="L", email="e@ex.com", password_hash="h")
    cat = Category(name="Active", is_active=True)
    session.add_all([user, cat])
    session.commit()
    
    photo = FileStorage(stream=BytesIO(b"data"), filename="test.jpg", content_type="image/jpeg")
    
    report = report_controller.create_report(
        reporter=user,
        category_id=cat.id,
        title="New Report",
        description="Some description",
        latitude=45.0,
        longitude=7.0,
        photos=[photo]
    )
    
    assert report.id is not None
    assert report.title == "New Report"
    assert len(report.photos) == 1

@pytest.mark.integration
def test_follow_unfollow_report(report_controller, session):
    user = User(username="u", first_name="F", last_name="L", email="e@ex.com", password_hash="h")
    cat = Category(name="Cat")
    session.add_all([user, cat])
    session.flush()
    
    r = Report(title="T", description="D", latitude=0, longitude=0, category_id=cat.id, status=ReportStatus.RESOLVED)
    session.add(r)
    session.commit()
    
    # Follow
    report_followed = report_controller.follow_report(r.id, user)
    session.refresh(report_followed)
    assert len(report_followed.followers) == 1
    
    # Unfollow
    report_unfollowed = report_controller.unfollow_report(r.id, user)
    session.refresh(report_unfollowed)
    assert len(report_unfollowed.followers) == 0

@pytest.mark.integration
def test_export_rows(report_controller, session):
    cat = Category(name="Export")
    session.add(cat)
    session.commit()
    
    r = Report(title="ExportMe", description="D", latitude=10.0, longitude=20.0, category_id=cat.id, status=ReportStatus.RESOLVED)
    session.add(r)
    session.commit()
    
    rows = report_controller.export_rows(category_id=cat.id)
    assert len(rows) == 1
    assert rows[0]["title"] == "ExportMe"
    assert rows[0]["latitude"] == 10.0

@pytest.mark.integration
def test_messages_workflow(report_controller, session):
    u1 = User(username="u1", first_name="F1", last_name="L1", email="e1@ex.com", password_hash="h", role=Role.ADMIN)
    u2 = User(username="u2", first_name="F2", last_name="L2", email="e2@ex.com", password_hash="h")
    cat = Category(name="Cat")
    session.add_all([u1, u2, cat])
    session.flush()
    
    r = Report(title="T", description="D", latitude=0, longitude=0, category_id=cat.id, reporter_id=u2.id, status=ReportStatus.RESOLVED)
    session.add(r)
    session.commit()
    
    # Send message
    msg = report_controller.send_message(r, u1, "Hello from admin")
    assert msg.body == "Hello from admin"
    
    # List messages
    messages = report_controller.list_messages(r, u2)
    assert len(messages) == 1
    assert messages[0].body == "Hello from admin"
