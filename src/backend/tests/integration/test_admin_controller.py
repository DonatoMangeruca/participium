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
