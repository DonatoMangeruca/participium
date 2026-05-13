from __future__ import annotations

import pytest
from unittest.mock import MagicMock

from participium.database import close_connection, create_all, get_session, open_connection
from participium.models.user import User
from participium.models.category import Category
from participium.models.report import Report
from participium.models.enums import Role, ReportStatus
from participium.repositories.user_repository import UserRepository
from participium.repositories.category_repository import CategoryRepository
from participium.repositories.token_repository import TokenRepository
from participium.repositories.notification_repository import NotificationRepository
from participium.repositories.report_repository import ReportRepository
from participium.services.user_service import UserService
from participium.services.category_service import CategoryService
from participium.services.statistics_service import StatisticsService
from participium.controllers.admin_controller import AdminController
from participium.core.exceptions import NotFoundError, ValidationError

@pytest.fixture
def db_session(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite+pysqlite:///:memory:")
    open_connection()
    create_all()
    session = get_session()
    yield session
    close_connection()

@pytest.fixture
def admin_controller(db_session):
    user_repo = UserRepository(db_session)
    category_repo = CategoryRepository(db_session)
    token_repo = TokenRepository(db_session)
    notification_repo = NotificationRepository(db_session)
    report_repo = ReportRepository(db_session)
    
    mock_storage_service = MagicMock()
    
    user_service = UserService(
        session=db_session,
        user_repository=user_repo,
        category_repository=category_repo,
        token_repository=token_repo,
        notification_repository=notification_repo,
        storage_service=mock_storage_service
    )
    
    category_service = CategoryService(
        session=db_session,
        category_repository=category_repo
    )
    
    statistics_service = StatisticsService(
        report_repository=report_repo
    )
    
    return AdminController(category_service, user_service, statistics_service)

@pytest.mark.integration
def test_category_management(admin_controller, db_session):
    # Create
    cat = admin_controller.create_category("New Category")
    assert cat.id is not None
    assert cat.name == "New Category"
    
    # List
    categories = admin_controller.list_categories()
    assert any(c.name == "New Category" for c in categories)
    
    # Update
    updated = admin_controller.update_category(cat.id, {"name": "Updated Name", "is_active": False})
    assert updated.name == "Updated Name"
    assert updated.is_active is False
    
    # List active only
    active_cats = admin_controller.list_categories(active_only=True)
    assert not any(c.id == cat.id for c in active_cats)

@pytest.mark.integration
def test_create_category_duplicate(admin_controller, db_session):
    admin_controller.create_category("Duplicate")
    with pytest.raises(ValidationError, match="already exists"):
        admin_controller.create_category("Duplicate")

@pytest.mark.integration
def test_update_category_not_found(admin_controller):
    with pytest.raises(NotFoundError):
        admin_controller.update_category(999, {"name": "New"})

@pytest.mark.integration
def test_user_management(admin_controller, db_session):
    # Create User
    payload = {
        "username": "adminuser",
        "first_name": "A",
        "last_name": "U",
        "email": "au@ex.com",
        "password": "pass",
        "role": Role.CITIZEN
    }
    user = admin_controller.create_user(payload)
    assert user.username == "adminuser"
    
    # List Users
    users = admin_controller.list_users()
    assert any(u.username == "adminuser" for u in users)
    
    # Update User (changing role to operator requires category)
    cat = admin_controller.create_category("OpCat")
    updated_user = admin_controller.update_user(user.id, {"role": Role.OPERATOR, "category_id": cat.id})
    assert updated_user.role == Role.OPERATOR
    assert updated_user.category_id == cat.id

@pytest.mark.integration
def test_admin_statistics(admin_controller, db_session):
    # Setup some data for stats
    cat = Category(name="StatsCat")
    db_session.add(cat)
    db_session.commit()
    
    user = User(username="u", first_name="F", last_name="L", email="e@ex.com", password_hash="h")
    db_session.add(user)
    db_session.commit()
    
    report = Report(
        title="T", description="D", latitude=0, longitude=0, 
        category_id=cat.id, reporter_id=user.id, status=ReportStatus.RESOLVED
    )
    db_session.add(report)
    db_session.commit()
    
    stats = admin_controller.admin_statistics()
    assert "reports_by_status" in stats
    assert stats["reports_by_status"][ReportStatus.RESOLVED.value] == 1
    assert "reports_by_type" in stats
    assert stats["reports_by_type"]["StatsCat"] == 1
    assert "reports_by_reporter" in stats
    assert f"u ({user.id})" in stats["reports_by_reporter"]
