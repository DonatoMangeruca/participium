from __future__ import annotations

import pytest
from datetime import datetime

from unittest.mock import MagicMock
from io import BytesIO
from werkzeug.datastructures import FileStorage

from participium.database import close_connection, create_all, get_session, open_connection
from participium.models.user import User
from participium.models.category import Category
from participium.models.report import Report, ReportPhoto, ReportStatusHistory
from participium.models.enums import Role, ReportStatus
from participium.repositories.report_repository import ReportRepository
from participium.repositories.category_repository import CategoryRepository
from participium.services.report_service import ReportService

@pytest.fixture
def db_setup(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite+pysqlite:///:memory:")
    open_connection()
    create_all()
    session = get_session()
    yield session
    close_connection()

@pytest.mark.integration
def test_create_report_success(db_setup):
    session = db_setup
    repo = ReportRepository(session)
    cat_repo = CategoryRepository(session)
    mock_storage = MagicMock()
    mock_storage.save.return_value = "photo_path.jpg"
    
    service = ReportService(session, repo, cat_repo, storage_service=mock_storage)

    user = User(username="reporter", first_name="F", last_name="L", email="r@ex.com", password_hash="h")
    cat = Category(name="Active Cat", is_active=True)
    session.add_all([user, cat])
    session.commit()

    photo = FileStorage(stream=BytesIO(b"content"), filename="img.jpg", content_type="image/jpeg")
    
    report = service.create_report(
        reporter=user,
        category_id=cat.id,
        title="New Report",
        description="Desc",
        latitude=10.0,
        longitude=20.0,
        photos=[photo]
    )

    assert report.id is not None
    assert report.status == ReportStatus.PENDING_APPROVAL
    assert len(report.photos) == 1
    assert report.photos[0].file_path == "photo_path.jpg"
    
    # Check history
    history = session.query(ReportStatusHistory).filter_by(report_id=report.id).all()
    assert len(history) == 1
    assert history[0].new_status == ReportStatus.PENDING_APPROVAL

@pytest.mark.integration
def test_list_and_get_reports(db_setup):
    session = db_setup
    repo = ReportRepository(session)
    cat_repo = CategoryRepository(session)
    service = ReportService(session, repo, cat_repo, storage_service=None)

    cat = Category(name="Test Category")
    session.add(cat)
    session.commit()

    r1 = Report(title="R1", description="D1", latitude=0, longitude=0, category_id=cat.id, status=ReportStatus.RESOLVED)
    r2 = Report(title="R2", description="D2", latitude=0, longitude=0, category_id=cat.id, status=ReportStatus.PENDING_APPROVAL)
    session.add_all([r1, r2])
    session.commit()

    # list_public_reports
    public = service.list_public_reports()
    assert len(public) == 1
    assert public[0].id == r1.id

    # get_report
    fetched = service.get_report(r1.id)
    assert fetched.title == "R1"

    # get_accessible_report
    # Public report - no user
    assert service.get_accessible_report(r1.id, None).id == r1.id
    
    # Private report - admin
    admin = User(username="admin", role=Role.ADMIN, first_name="A", last_name="D", email="a@ex.com", password_hash="h")
    session.add(admin)
    session.commit()
    assert service.get_accessible_report(r2.id, admin).id == r2.id

def test_list_user_reports(db_setup):
    session = db_setup
    repo = ReportRepository(session)
    cat_repo = CategoryRepository(session)
    service = ReportService(session, repo, cat_repo, storage_service=None)

    user = User(username="u", first_name="F", last_name="L", email="e@ex.com", password_hash="h")
    cat = Category(name="Cat")
    session.add_all([user, cat])
    session.flush()

    r = Report(title="T", description="D", latitude=0, longitude=0, category_id=cat.id, reporter_id=user.id)
    session.add(r)
    session.commit()

    user_reports = service.list_user_reports(user)
    assert len(user_reports) == 1
    assert user_reports[0].id == r.id

@pytest.mark.integration
def test_follow_unfollow_report(db_setup):
    session = db_setup
    repo = ReportRepository(session)
    cat_repo = CategoryRepository(session)
    service = ReportService(session, repo, cat_repo, storage_service=None)

    user = User(username="u", first_name="F", last_name="L", email="e@ex.com", password_hash="h")
    cat = Category(name="Cat")
    session.add_all([user, cat])
    session.flush()

    r = Report(title="T", description="D", latitude=0, longitude=0, category_id=cat.id, status=ReportStatus.RESOLVED)
    session.add(r)
    session.commit()

    # Follow
    service.follow_report(r.id, user)
    session.refresh(r)
    assert len(r.followers) == 1

    # Unfollow
    service.unfollow_report(r.id, user)
    session.refresh(r)
    assert len(r.followers) == 0

@pytest.mark.integration
def test_list_pending_and_operator_reports(db_setup):
    session = db_setup
    repo = ReportRepository(session)
    cat_repo = CategoryRepository(session)
    service = ReportService(session, repo, cat_repo, storage_service=None)

    cat1 = Category(name="C1")
    cat2 = Category(name="C2")
    session.add_all([cat1, cat2])
    session.commit()

    r_pending = Report(title="P", description="D", latitude=0, longitude=0, category_id=cat1.id, status=ReportStatus.PENDING_APPROVAL)
    r_assigned = Report(title="A", description="D", latitude=0, longitude=0, category_id=cat2.id, status=ReportStatus.ASSIGNED)
    session.add_all([r_pending, r_assigned])
    session.commit()

    # Pending list
    pending = service.list_pending_reports({})
    assert len(pending) == 1
    assert pending[0].id == r_pending.id

    # Operator list
    op = User(username="op", role=Role.OPERATOR, category_id=cat2.id, first_name="F", last_name="L", email="o@ex.com", password_hash="h")
    session.add(op)
    session.commit()
    
    op_reports = service.list_operator_reports(op)
    assert len(op_reports) == 1
    assert op_reports[0].id == r_assigned.id

@pytest.mark.integration
def test_assign_report(db_setup):
    session = db_setup
    repo = ReportRepository(session)
    cat_repo = CategoryRepository(session)
    mock_notif = MagicMock()
    service = ReportService(session, repo, cat_repo, storage_service=None, notification_service=mock_notif)

    cat = Category(name="Cat")
    session.add(cat)
    session.flush()

    op = User(username="op", role=Role.OPERATOR, category_id=cat.id, first_name="F", last_name="L", email="o@ex.com", password_hash="h")
    session.add(op)
    session.flush()

    r = Report(title="T", description="D", latitude=0, longitude=0, category_id=cat.id, status=ReportStatus.PENDING_APPROVAL)
    session.add(r)
    session.commit()

    updated = service.assign_report(r.id, op)
    assert updated.status == ReportStatus.ASSIGNED
    mock_notif.notify_status_change.assert_called_once()

@pytest.mark.integration
def test_update_status(db_setup):
    session = db_setup
    repo = ReportRepository(session)
    cat_repo = CategoryRepository(session)
    mock_notif = MagicMock()
    service = ReportService(session, repo, cat_repo, storage_service=None, notification_service=mock_notif)

    cat = Category(name="Cat")
    session.add(cat)
    session.flush()

    op = User(username="op", role=Role.OPERATOR, category_id=cat.id, first_name="F", last_name="L", email="o@ex.com", password_hash="h")
    session.add(op)
    session.flush()

    r = Report(title="T", description="D", latitude=0, longitude=0, category_id=cat.id, status=ReportStatus.ASSIGNED)
    session.add(r)
    session.commit()

    updated = service.update_status(r.id, op, ReportStatus.IN_PROGRESS.value, note="Work started")
    assert updated.status == ReportStatus.IN_PROGRESS
    mock_notif.notify_status_change.assert_called_once()

@pytest.mark.integration
def test_export_rows(db_setup):
    session = db_setup
    repo = ReportRepository(session)
    cat_repo = CategoryRepository(session)
    service = ReportService(session, repo, cat_repo, storage_service=None)

    cat = Category(name="Export")
    session.add(cat)
    session.commit()

    r = Report(title="ExportMe", description="D", latitude=10.0, longitude=20.0, category_id=cat.id, status=ReportStatus.RESOLVED)
    session.add(r)
    session.commit()

    rows = service.export_rows(category_id=cat.id)
    assert len(rows) == 1
    assert rows[0]["title"] == "ExportMe"
