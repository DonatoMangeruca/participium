from __future__ import annotations

import pytest
from datetime import datetime, timedelta

from participium.database import close_connection, create_all, get_session, open_connection
from participium.models.user import User
from participium.models.category import Category
from participium.models.report import Report
from participium.models.enums import ReportStatus
from participium.repositories.report_repository import ReportRepository
from participium.services.statistics_service import StatisticsService
from participium.controllers.statistics_controller import StatisticsController

@pytest.fixture
def db_session(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite+pysqlite:///:memory:")
    open_connection()
    create_all()
    session = get_session()
    yield session
    close_connection()

@pytest.fixture
def statistics_controller(db_session):
    report_repo = ReportRepository(db_session)
    statistics_service = StatisticsService(report_repo)
    return StatisticsController(statistics_service)

@pytest.mark.integration
def test_public_statistics_empty(statistics_controller):
    stats = statistics_controller.public_statistics()
    assert stats["total_reports"] == 0
    assert stats["reports_by_category"] == {}
    assert stats["trends"] == {}

@pytest.mark.integration
def test_public_statistics_data(statistics_controller, db_session):
    # Setup data
    cat1 = Category(name="Pothole")
    cat2 = Category(name="Vandalism")
    db_session.add_all([cat1, cat2])
    db_session.commit()
    
    # Create reports with different statuses and dates
    # PUBLIC_VISIBLE_STATUSES usually includes RESOLVED, IN_PROGRESS etc.
    # Based on report_repository, it uses PUBLIC_VISIBLE_STATUSES.
    # Let's assume RESOLVED and IN_PROGRESS are public.
    
    r1 = Report(
        title="R1", description="D1", latitude=0, longitude=0, 
        category_id=cat1.id, status=ReportStatus.RESOLVED,
        created_at=datetime(2023, 1, 10)
    )
    r2 = Report(
        title="R2", description="D2", latitude=0, longitude=0, 
        category_id=cat1.id, status=ReportStatus.IN_PROGRESS,
        created_at=datetime(2023, 1, 10)
    )
    r3 = Report(
        title="R3", description="D3", latitude=0, longitude=0, 
        category_id=cat2.id, status=ReportStatus.RESOLVED,
        created_at=datetime(2023, 1, 11)
    )
    # This one should be hidden if it's PENDING_APPROVAL
    r4 = Report(
        title="R4", description="D4", latitude=0, longitude=0, 
        category_id=cat1.id, status=ReportStatus.PENDING_APPROVAL,
        created_at=datetime(2023, 1, 12)
    )
    
    db_session.add_all([r1, r2, r3, r4])
    db_session.commit()
    
    # Test day granularity
    stats = statistics_controller.public_statistics(granularity="day")
    assert stats["total_reports"] == 3 # r1, r2, r3
    assert stats["reports_by_category"] == {"Pothole": 2, "Vandalism": 1}
    assert stats["trends"] == {"2023-01-10": 2, "2023-01-11": 1}

    # Test month granularity
    stats_month = statistics_controller.public_statistics(granularity="month")
    assert stats_month["trends"] == {"2023-01": 3}

    # Test week granularity
    stats_week = statistics_controller.public_statistics(granularity="week")
    # 2023-01-10 is Tuesday, week 02
    assert stats_week["trends"] == {"2023-W02": 3}
