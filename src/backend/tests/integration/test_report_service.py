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
from participium.core.exceptions import NotFoundError, AuthorizationError, ValidationError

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

@pytest.mark.integration
def test_report_service_exceptions(db_setup):
    session = db_setup
    repo = ReportRepository(session)
    cat_repo = CategoryRepository(session)
    service = ReportService(session, repo, cat_repo, storage_service=None)

    # get_report Not Found
    with pytest.raises(NotFoundError):
        service.get_report(999)

    # get_accessible_report Auth Errors
    user = User(username="u", role=Role.CITIZEN, first_name="F", last_name="L", email="e@ex.com", password_hash="h")
    cat = Category(name="Cat")
    session.add_all([user, cat])
    session.flush()
    r_private = Report(title="T", description="D", latitude=0, longitude=0, category_id=cat.id, status=ReportStatus.PENDING_APPROVAL)
    session.add(r_private)
    session.commit()

    with pytest.raises(AuthorizationError):
        service.get_accessible_report(r_private.id, None) # Anon accessing private
    
    other_user = User(username="other", role=Role.CITIZEN, first_name="F", last_name="L", email="o@ex.com", password_hash="h")
    session.add(other_user)
    session.commit()
    with pytest.raises(AuthorizationError):
        service.get_accessible_report(r_private.id, other_user) # Other citizen accessing private

    # create_report Validations
    with pytest.raises(ValidationError, match="valid active category"):
        service.create_report(user, None, "T", "D", 0, 0, [])
    
    inactive_cat = Category(name="Inactive", is_active=False)
    session.add(inactive_cat)
    session.commit()
    with pytest.raises(ValidationError, match="valid active category"):
        service.create_report(user, inactive_cat.id, "T", "D", 0, 0, [])

    with pytest.raises(ValidationError, match="Title and description are required"):
        service.create_report(user, cat.id, "", "D", 0, 0, [])

    with pytest.raises(ValidationError, match="Latitude and longitude are required"):
        service.create_report(user, cat.id, "T", "D", None, 0, [])

    with pytest.raises(ValidationError, match="must be valid numbers"):
        service.create_report(user, cat.id, "T", "D", "not a number", 0, [])

    with pytest.raises(ValidationError, match="photo is required"):
        service.create_report(user, cat.id, "T", "D", 0, 0, [])

    too_many_photos = [FileStorage(filename=f"i{i}.jpg") for i in range(4)]
    with pytest.raises(ValidationError, match="at most 3 photos"):
        service.create_report(user, cat.id, "T", "D", 0, 0, too_many_photos)

    # follow_report Validations
    with pytest.raises(ValidationError, match="Only published reports can be followed"):
        service.follow_report(r_private.id, user)

    # assign_report Validations
    with pytest.raises(AuthorizationError):
        service.assign_report(r_private.id, user) # Citizen cannot assign
    
    # update_status Validations
    with pytest.raises(AuthorizationError):
        service.update_status(r_private.id, user, ReportStatus.ASSIGNED.value) # Citizen
    
    with pytest.raises(ValidationError, match="Invalid report status"):
        # We need an admin to pass the first check
        admin = User(username="admin_ex", role=Role.ADMIN, first_name="A", last_name="D", email="ae@ex.com", password_hash="h")
        session.add(admin)
        session.commit()
        service.update_status(r_private.id, admin, "InvalidStatus")

    with pytest.raises(ValidationError, match="Rejection reason is required"):
        admin = session.query(User).filter_by(username="admin_ex").first()
        service.update_status(r_private.id, admin, ReportStatus.REJECTED.value, note="")

    # _ensure_operator_category_access (indirectly via update_status)
    cat2 = Category(name="OtherCat")
    session.add(cat2)
    session.commit()
    op_cat2 = User(username="op2", role=Role.OPERATOR, category_id=cat2.id, first_name="F", last_name="L", email="o2@ex.com", password_hash="h")
    session.add(op_cat2)
    session.commit()
    with pytest.raises(AuthorizationError, match="not belong to your category"):
        service.update_status(r_private.id, op_cat2, ReportStatus.ASSIGNED.value)

@pytest.mark.integration
def test_report_service_remaining_branches(db_setup):
    session = db_setup
    repo = ReportRepository(session)
    cat_repo = CategoryRepository(session)
    mock_notif = MagicMock()
    mock_storage = MagicMock()
    mock_storage.save.return_value = "branch_photo.jpg"
    service = ReportService(session, repo, cat_repo, storage_service=mock_storage, notification_service=mock_notif)

    cat = Category(name="Cat")
    session.add(cat)
    session.commit()
    user = User(username="u", role=Role.CITIZEN, first_name="F", last_name="L", email="e@ex.com", password_hash="h")
    session.add(user)
    session.commit()

    # 123-124: create_report with category_id as string
    photo = FileStorage(stream=BytesIO(b"d"), filename="i.jpg")
    r = service.create_report(user, str(cat.id), "T", "D", 0, 0, [photo])
    assert r.category_id == cat.id

    # Make it public so it can be followed
    r.status = ReportStatus.RESOLVED
    session.commit()

    # 187: follow_report already followed
    service.follow_report(r.id, user)
    service.follow_report(r.id, user) # Should return early
    session.refresh(r)
    assert len(r.followers) == 1

    # 195: unfollow_report non-existent follower
    other_user = User(username="o", role=Role.CITIZEN, first_name="F", last_name="L", email="o@ex.com", password_hash="h")
    session.add(other_user)
    session.commit()
    service.unfollow_report(r.id, other_user) # Should return early
    session.refresh(r)
    assert len(r.followers) == 1

    # 216: assign_report not pending
    r.status = ReportStatus.RESOLVED
    session.commit()
    admin = User(username="adm", role=Role.ADMIN, first_name="A", last_name="D", email="a@ex.com", password_hash="h")
    session.add(admin)
    session.commit()
    with pytest.raises(ValidationError, match="Only pending reports can be assigned"):
        service.assign_report(r.id, admin)

    # 338: _ensure_operator_category_access operator matches category
    op = User(username="op", role=Role.OPERATOR, category_id=cat.id, first_name="F", last_name="L", email="op@ex.com", password_hash="h")
    session.add(op)
    session.commit()
    # This status update should succeed because op matches category
    r.status = ReportStatus.PENDING_APPROVAL
    session.commit()
    service.update_status(r.id, op, ReportStatus.ASSIGNED.value)
    assert r.status == ReportStatus.ASSIGNED

    # 84: Reporter accessing own private report
    r_private = Report(title="Priv", description="D", latitude=0, longitude=0, category_id=cat.id, reporter_id=user.id, status=ReportStatus.PENDING_APPROVAL)
    session.add(r_private)
    session.commit()
    assert service.get_accessible_report(r_private.id, user).id == r_private.id

    # 84: Admin accessing public report (should hit is_public and return early, 
    # but let's make sure we have a case for non-public where user is admin)
    # Already covered by test_list_and_get_reports? 
    # Let's add a specific one here.
    admin = User(username="admin_final", role=Role.ADMIN, first_name="A", last_name="D", email="af@ex.com", password_hash="h")
    session.add(admin)
    session.commit()
    assert service.get_accessible_report(r_private.id, admin).id == r_private.id

    # 123-124: try/except with invalid category_id
    with pytest.raises(ValidationError, match="valid active category"):
        service.create_report(user, "not-an-int", "T", "D", 0, 0, [photo])

    # 84: Operator accessing non-public report in their category
    op = User(username="op_acc", role=Role.OPERATOR, category_id=cat.id, first_name="F", last_name="L", email="oacc@ex.com", password_hash="h")
    session.add(op)
    session.commit()
    session.refresh(op)
    assert service.get_accessible_report(r_private.id, op).id == r_private.id

    # 338: Admin assign report (hits return in _ensure_operator_category_access)
    r_pending = Report(title="P", description="D", latitude=0, longitude=0, category_id=cat.id, status=ReportStatus.PENDING_APPROVAL)
    session.add(r_pending)
    session.commit()
    admin = User(username="admin_ensure", role=Role.ADMIN, first_name="A", last_name="D", email="ae@ex.com", password_hash="h")
    session.add(admin)
    session.commit()
    session.refresh(admin)
    service.assign_report(r_pending.id, admin)
    assert r_pending.status == ReportStatus.ASSIGNED
    
    # Direct call to hit 338 return statement
    service._ensure_operator_category_access(admin, r_pending)

@pytest.mark.integration
def test_report_service_admin_logic(db_setup):
    session = db_setup
    repo = ReportRepository(session)
    cat_repo = CategoryRepository(session)
    mock_notif = MagicMock()
    service = ReportService(session, repo, cat_repo, storage_service=None, notification_service=mock_notif)

    cat = Category(name="AdminCat")
    session.add(cat)
    session.commit()

    admin = User(username="superadmin", role=Role.ADMIN, first_name="S", last_name="A", email="sa@ex.com", password_hash="h")
    session.add(admin)
    session.commit()

    report = Report(title="T", description="D", latitude=0, longitude=0, category_id=cat.id, status=ReportStatus.PENDING_APPROVAL)
    session.add(report)
    session.commit()

    # This MUST hit _ensure_operator_category_access and the return for Role.ADMIN
    service.assign_report(report.id, admin)
    assert report.status == ReportStatus.ASSIGNED
