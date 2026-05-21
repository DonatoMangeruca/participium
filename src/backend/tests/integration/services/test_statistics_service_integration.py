import pytest
from datetime import datetime

from participium.models import Category, Report, User
from participium.models.enums import ReportStatus, Role
from participium.repositories.report_repository import ReportRepository
from participium.services.statistics_service import StatisticsService
from tests.integration.fixtures import TestSession

# test di integrazione tra statistics service e report repository

ROAD_CATEGORY = "Roads"
LIGHTING_CATEGORY = "Lighting"
WASTE_CATEGORY = "Waste"

ALICE_USERNAME = "alice"
BOB_USERNAME = "bob"


def make_user(username, email, role=Role.CITIZEN):
    return User(
        username=username,
        first_name=username.capitalize(),
        last_name="Citizen",
        email=email,
        password_hash="hash",
        role=role,
        is_active=True,
        is_email_verified=True,
    )


def make_report(category, status, reporter, created_at):
    return Report(
        title=f"{category.name} report",
        description="Integration test report",
        latitude=45.0703,
        longitude=7.6869,
        status=status,
        reporter=reporter,
        category=category,
        created_at=created_at,
        updated_at=created_at,
    )


def seed_reports(session):
    road = Category(name=ROAD_CATEGORY, is_active=True)
    lighting = Category(name=LIGHTING_CATEGORY, is_active=True)
    waste = Category(name=WASTE_CATEGORY, is_active=True)

    alice = make_user(ALICE_USERNAME, "alice@example.com")
    bob = make_user(BOB_USERNAME, "bob@example.com")

    reports = [
        make_report(road, ReportStatus.RESOLVED, alice, datetime(2026, 5, 14, 10, 0)),
        make_report(road, ReportStatus.ASSIGNED, alice, datetime(2026, 5, 14, 12, 0)),
        make_report(lighting, ReportStatus.PENDING_APPROVAL, bob, datetime(2026, 5, 15, 9, 0)),
        make_report(waste, ReportStatus.REJECTED, None, datetime(2026, 5, 16, 9, 0)),
    ]

    session.add_all([road, lighting, waste, alice, bob, *reports])
    session.commit()

    return reports


@pytest.mark.integration
class TestStatisticsServiceIntegration(TestSession):
    @pytest.fixture(autouse=True)
    def setup_service(self, setup_session):
        repository = ReportRepository(self.session)
        self.service = StatisticsService(repository)

    def test_public_statistics_uses_report_repository_public_filter(self):
        seed_reports(self.session)

        result = self.service.public_statistics()

        assert result == {
            "reports_by_category": {ROAD_CATEGORY: 2},
            "trends": {"2026-05-14": 2},
            "total_reports": 2,
        }

    def test_admin_statistics_uses_report_repository_all_reports(self):
        seed_reports(self.session)

        result = self.service.admin_statistics()

        assert result["reports_by_status"] == {
            ReportStatus.RESOLVED.value: 1,
            ReportStatus.ASSIGNED.value: 1,
            ReportStatus.PENDING_APPROVAL.value: 1,
            ReportStatus.REJECTED.value: 1,
        }
        assert result["reports_by_type"] == {
            ROAD_CATEGORY: 2,
            LIGHTING_CATEGORY: 1,
            WASTE_CATEGORY: 1,
        }
        assert result["reports_by_reporter"] == {
            "alice (1)": 2,
            "bob (2)": 1,
            "Deleted Citizen": 1,
        }
