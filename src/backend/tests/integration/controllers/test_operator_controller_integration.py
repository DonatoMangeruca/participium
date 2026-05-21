from __future__ import annotations

import pytest
from unittest.mock import MagicMock

from participium.database import close_connection, create_all, get_session, open_connection
from participium.models.user import User
from participium.models.category import Category
from participium.models.report import Report
from participium.models.enums import Role, ReportStatus
from participium.repositories.report_repository import ReportRepository
from participium.repositories.category_repository import CategoryRepository
from participium.services.report_service import ReportService
from participium.services.notification_service import NotificationService
from participium.controllers.operator_controller import OperatorController
from participium.core.exceptions import AuthorizationError, ValidationError

@pytest.fixture
def db_session(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite+pysqlite:///:memory:")
    open_connection()
    create_all()
    session = get_session()
    yield session
    close_connection()

@pytest.fixture
def operator_controller(db_session):
    report_repo = ReportRepository(db_session)
    category_repo = CategoryRepository(db_session)
    
    mock_storage_service = MagicMock()
    mock_notification_service = MagicMock()
    # Mocking unread message counts
    mock_notification_service.count_unread_message_notifications_by_report.return_value = {1: 5}
    
    report_service = ReportService(
        session=db_session,
        report_repository=report_repo,
        category_repository=category_repo,
        storage_service=mock_storage_service,
        notification_service=mock_notification_service
    )
    
    return OperatorController(report_service, mock_notification_service)

@pytest.mark.integration
def test_build_dashboard_admin(operator_controller, db_session):
    # Setup data
    admin = User(username="admin", role=Role.ADMIN, first_name="A", last_name="D", email="a@ex.com", password_hash="h")
    cat1 = Category(name="Cat1")
    cat2 = Category(name="Cat2")
    db_session.add_all([admin, cat1, cat2])
    db_session.commit()
    
    r_pending = Report(title="P", description="D", latitude=0, longitude=0, category_id=cat1.id, status=ReportStatus.PENDING_APPROVAL)
    r_assigned = Report(title="A", description="D", latitude=0, longitude=0, category_id=cat2.id, status=ReportStatus.ASSIGNED)
    db_session.add_all([r_pending, r_assigned])
    db_session.commit()
    
    dashboard = operator_controller.build_dashboard(admin)
    
    assert len(dashboard.pending_reports) == 1
    assert dashboard.pending_reports[0].id == r_pending.id
    # Admin sees all assigned reports in this implementation of list_operator_reports
    assert any(r.id == r_assigned.id for r in dashboard.assigned_reports)
    assert dashboard.unread_message_counts == {1: 5}

@pytest.mark.integration
def test_build_dashboard_admin_with_filters(operator_controller, db_session):
    # Setup data
    admin = User(username="admin_filtered", role=Role.ADMIN, first_name="A", last_name="D", email="af@ex.com", password_hash="h")
    cat1 = Category(name="CatF1")
    cat2 = Category(name="CatF2")
    db_session.add_all([admin, cat1, cat2])
    db_session.commit()
    
    # Only CatF1 should be matched by filters
    r1 = Report(title="P1", description="D", latitude=0, longitude=0, category_id=cat1.id, status=ReportStatus.PENDING_APPROVAL)
    r2 = Report(title="P2", description="D", latitude=0, longitude=0, category_id=cat2.id, status=ReportStatus.PENDING_APPROVAL)
    db_session.add_all([r1, r2])
    db_session.commit()
    
    dashboard = operator_controller.build_dashboard(admin, filters={"category_id": cat1.id})
    
    assert len(dashboard.pending_reports) == 1
    assert dashboard.pending_reports[0].id == r1.id

@pytest.mark.integration
def test_build_dashboard_operator_with_filters(operator_controller, db_session):
    # Setup data
    cat1 = Category(name="CatOp1")
    db_session.add(cat1)
    db_session.commit()
    
    op = User(username="op_f", role=Role.OPERATOR, category_id=cat1.id, first_name="O", last_name="P", email="of@ex.com", password_hash="h")
    db_session.add(op)
    db_session.commit()
    
    # Reports in op's category
    r1 = Report(title="R1", description="D", latitude=0, longitude=0, category_id=cat1.id, status=ReportStatus.PENDING_APPROVAL)
    db_session.add(r1)
    db_session.commit()
    
    # Test with filters
    dashboard = operator_controller.build_dashboard(op, filters={"some_filter": "value"})
    assert len(dashboard.pending_reports) == 1
    assert dashboard.pending_reports[0].id == r1.id

@pytest.mark.integration
def test_build_dashboard_citizen(operator_controller, db_session):
    # Setup data
    citizen = User(username="citizen", role=Role.CITIZEN, first_name="C", last_name="Z", email="c@ex.com", password_hash="h")
    db_session.add(citizen)
    db_session.commit()
    
    dashboard = operator_controller.build_dashboard(citizen)
    
    # Citizen should see no pending reports as per controller logic
    assert len(dashboard.pending_reports) == 0

@pytest.mark.integration
def test_build_dashboard_operator(operator_controller, db_session):
    # Setup data
    cat1 = Category(name="Cat1")
    cat2 = Category(name="Cat2")
    db_session.add_all([cat1, cat2])
    db_session.commit()
    
    op = User(username="op", role=Role.OPERATOR, category_id=cat1.id, first_name="O", last_name="P", email="o@ex.com", password_hash="h")
    db_session.add(op)
    db_session.commit()
    
    # Reports in op's category
    r1_pending = Report(title="P1", description="D", latitude=0, longitude=0, category_id=cat1.id, status=ReportStatus.PENDING_APPROVAL)
    # Reports in other category
    r2_pending = Report(title="P2", description="D", latitude=0, longitude=0, category_id=cat2.id, status=ReportStatus.PENDING_APPROVAL)
    
    db_session.add_all([r1_pending, r2_pending])
    db_session.commit()
    
    dashboard = operator_controller.build_dashboard(op)
    
    # Operator should only see pending reports in their category
    assert len(dashboard.pending_reports) == 1
    assert dashboard.pending_reports[0].id == r1_pending.id

@pytest.mark.integration
def test_assign_report_success(operator_controller, db_session):
    cat = Category(name="Cat")
    db_session.add(cat)
    db_session.commit()
    
    op = User(username="op", role=Role.OPERATOR, category_id=cat.id, first_name="O", last_name="P", email="o@ex.com", password_hash="h")
    db_session.add(op)
    db_session.commit()
    
    report = Report(title="T", description="D", latitude=0, longitude=0, category_id=cat.id, status=ReportStatus.PENDING_APPROVAL)
    db_session.add(report)
    db_session.commit()
    
    updated_report = operator_controller.assign_report(report.id, op)
    
    assert updated_report.status == ReportStatus.ASSIGNED
    db_session.refresh(report)
    assert report.status == ReportStatus.ASSIGNED

@pytest.mark.integration
def test_assign_report_wrong_category(operator_controller, db_session):
    cat1 = Category(name="Cat1")
    cat2 = Category(name="Cat2")
    db_session.add_all([cat1, cat2])
    db_session.commit()
    
    op = User(username="op", role=Role.OPERATOR, category_id=cat1.id, first_name="O", last_name="P", email="o@ex.com", password_hash="h")
    db_session.add(op)
    db_session.commit()
    
    report = Report(title="T", description="D", latitude=0, longitude=0, category_id=cat2.id, status=ReportStatus.PENDING_APPROVAL)
    db_session.add(report)
    db_session.commit()
    
    with pytest.raises(AuthorizationError):
        operator_controller.assign_report(report.id, op)

@pytest.mark.integration
def test_update_status_success(operator_controller, db_session):
    cat = Category(name="Cat")
    db_session.add(cat)
    db_session.commit()
    
    op = User(username="op", role=Role.OPERATOR, category_id=cat.id, first_name="O", last_name="P", email="o@ex.com", password_hash="h")
    db_session.add(op)
    db_session.commit()
    
    report = Report(title="T", description="D", latitude=0, longitude=0, category_id=cat.id, status=ReportStatus.ASSIGNED)
    db_session.add(report)
    db_session.commit()
    
    updated_report = operator_controller.update_status(report.id, op, ReportStatus.IN_PROGRESS.value, "Starting work")
    
    assert updated_report.status == ReportStatus.IN_PROGRESS
    
@pytest.mark.integration
def test_update_status_rejection_requires_note(operator_controller, db_session):
    cat = Category(name="Cat")
    db_session.add(cat)
    db_session.commit()
    
    op = User(username="op", role=Role.OPERATOR, category_id=cat.id, first_name="O", last_name="P", email="o@ex.com", password_hash="h")
    db_session.add(op)
    db_session.commit()
    
    report = Report(title="T", description="D", latitude=0, longitude=0, category_id=cat.id, status=ReportStatus.PENDING_APPROVAL)
    db_session.add(report)
    db_session.commit()
    
    with pytest.raises(ValidationError):
        operator_controller.update_status(report.id, op, ReportStatus.REJECTED.value, note="")
