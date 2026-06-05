import pytest
from datetime import datetime

from participium.models import Category, Report, User
from participium.models.enums import ReportStatus, Role
from participium.repositories.report_repository import ReportRepository
from participium.services.statistics_service import StatisticsService
from tests.integration.fixtures import TestSession, TestData


ROAD_CATEGORY = "Roads"
LIGHTING_CATEGORY = "Lighting"
WASTE_CATEGORY = "Waste"

ALICE_USERNAME = "alice"
BOB_USERNAME = "bob"


@pytest.mark.integration
class TestStatisticsServiceIntegration(TestSession):

    TEST_INPUT_DATA = TestData({
        "category1": (Category, {
            "name": ROAD_CATEGORY,
            "is_active": True,
        }),
        "category2": (Category, {
            "name": LIGHTING_CATEGORY,
            "is_active": True,
        }),
        "category3": (Category, {
            "name": WASTE_CATEGORY,
            "is_active": True,
        }),
        "user1": (User, {
            "username": ALICE_USERNAME,
            "first_name": "Alice",
            "last_name": "Citizen",
            "email": "alice@example.com",
            "password_hash": "hash",
            "role": Role.CITIZEN,
            "is_active": True,
            "is_email_verified": True,
        }),
        "user2": (User, {
            "username": BOB_USERNAME,
            "first_name": "Bob",
            "last_name": "Citizen",
            "email": "bob@example.com",
            "password_hash": "hash",
            "role": Role.CITIZEN,
            "is_active": True,
            "is_email_verified": True,
        }),
        "report1": (Report, {
            "title": f"{ROAD_CATEGORY} report",
            "description": "Integration test report",
            "latitude": 45.0703,
            "longitude": 7.6869,
            "status": ReportStatus.RESOLVED,
            "reporter": "user1",
            "category": "category1",
            "created_at": datetime(2026, 5, 14, 10, 0),
            "updated_at": datetime(2026, 5, 14, 10, 0),
        }),
        "report2": (Report, {
            "title": f"{ROAD_CATEGORY} report",
            "description": "Integration test report",
            "latitude": 45.0703,
            "longitude": 7.6869,
            "status": ReportStatus.ASSIGNED,
            "reporter": "user1",
            "category": "category1",
            "created_at": datetime(2026, 5, 14, 12, 0),
            "updated_at": datetime(2026, 5, 14, 12, 0),
        }),
        "report3": (Report, {
            "title": f"{LIGHTING_CATEGORY} report",
            "description": "Integration test report",
            "latitude": 45.0703,
            "longitude": 7.6869,
            "status": ReportStatus.PENDING_APPROVAL,
            "reporter": "user2",
            "category": "category2",
            "created_at": datetime(2026, 5, 15, 9, 0),
            "updated_at": datetime(2026, 5, 15, 9, 0),
        }),
        "report4": (Report, {
            "title": f"{WASTE_CATEGORY} report",
            "description": "Integration test report",
            "latitude": 45.0703,
            "longitude": 7.6869,
            "status": ReportStatus.REJECTED,
            "reporter": None,
            "category": "category3",
            "created_at": datetime(2026, 5, 16, 9, 0),
            "updated_at": datetime(2026, 5, 16, 9, 0),
        }),
    })

    @pytest.fixture(autouse=True)
    def setup_service(self, setup_session):
        repository = ReportRepository(self.session)
        self.service = StatisticsService(repository)

    def test_public_statistics_uses_report_repository_public_filter(self):
        self.TEST_INPUT_DATA.setup_and_commit(self.session)

        result = self.service.public_statistics()

        assert result == {
            "reports_by_category": {
                ROAD_CATEGORY: 2,
            },
            "trends": {
                "2026-05-14": 2,
            },
            "total_reports": 2,
        }

    def test_admin_statistics_uses_report_repository_all_reports(self):
        self.TEST_INPUT_DATA.setup_and_commit(self.session)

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
        
    @pytest.mark.parametrize(
    ["granularity", "expected_trends"],
    [
        ["month", {"2026-05": 2}],
        ["week", {"2026-W20": 2}],
    ],
)
    def test_public_statistics_trends_with_different_granularity(self, granularity, expected_trends):
        self.TEST_INPUT_DATA.setup_and_commit(self.session)

        result = self.service.public_statistics(granularity=granularity)

        assert result["trends"] == expected_trends