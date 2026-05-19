from __future__ import annotations

import pytest
from datetime import datetime

from participium.database import close_connection, create_all, get_session, open_connection
from participium.models.user import User
from participium.models.category import Category
from participium.models.report import Report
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
