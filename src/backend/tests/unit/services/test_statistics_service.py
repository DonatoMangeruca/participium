import pytest
from datetime import datetime
from unittest.mock import Mock

from participium.models.category import Category
from participium.models.report import Report
from participium.models.enums import ReportStatus
from participium.models.user import User
from participium.services.statistics_service import StatisticsService


@pytest.mark.unit
class TestStatisticsService:
    @pytest.fixture
    def repository(self):
        return Mock()

    @pytest.fixture
    def service(self, repository):
        return StatisticsService(repository)

    @pytest.mark.parametrize(
        ("granularity", "reports", "expected_trends"),
        [
            (
                "day",
                [
                    Report(
                        category=Category(name="Road"),
                        status=ReportStatus(value="Pending Approval"),
                        created_at=datetime(2026, 5, 14, 10, 0),
                    ),
                    Report(
                        category=Category(name="Road"),
                        status=ReportStatus(value="Pending Approval"),
                        created_at=datetime(2026, 5, 14, 12, 0),
                    ),
                    Report(
                        category=Category(name="Lighting"),
                        status=ReportStatus(value="Pending Approval"),
                        created_at=datetime(2026, 5, 15, 9, 0),
                    ),
                ],
                {
                    "2026-05-14": 2,
                    "2026-05-15": 1,
                },
            ),
            (
                "week",
                [
                    Report(
                        category=Category(name="Road"),
                        status=ReportStatus(value="Pending Approval"),
                        created_at=datetime(2026, 1, 1, 10, 0),
                    ),
                    Report(
                        category=Category(name="Lighting"),
                        status=ReportStatus(value="Pending Approval"),
                        created_at=datetime(2026, 1, 4, 10, 0),
                    ),
                    Report(
                        category=Category(name="Waste"),
                        status=ReportStatus(value="Pending Approval"),
                        created_at=datetime(2026, 1, 5, 10, 0),
                    ),
                ],
                {
                    "2026-W01": 2,
                    "2026-W02": 1,
                },
            ),
            (
                "month",
                [
                    Report(
                        category=Category(name="Road"),
                        status=ReportStatus(value="Pending Approval"),
                        created_at=datetime(2026, 5, 31, 10, 0),
                    ),
                    Report(
                        category=Category(name="Lighting"),
                        status=ReportStatus(value="Pending Approval"),
                        created_at=datetime(2026, 6, 1, 10, 0),
                    ),
                ],
                {
                    "2026-05": 1,
                    "2026-06": 1,
                },
            ),
            (
                "year",
                [
                    Report(
                        category=Category(name="Road"),
                        status=ReportStatus(value="Pending Approval"),
                        created_at=datetime(2026, 5, 14, 10, 0),
                    ),
                ],
                {
                    "2026-05-14": 1,
                },
            ),
        ],
    )
    def test_public_statistics(
        self,
        service,
        repository,
        granularity,
        reports,
        expected_trends,
    ):
        repository.list_reports.return_value = reports

        result = service.public_statistics(granularity=granularity)

        repository.list_reports.assert_called_once_with(public_only=True)

        assert result["trends"] == expected_trends

    def test_public_statistics_returns_category_breakdown_and_total_reports(
        self,
        service,
        repository,
    ):
        repository.list_reports.return_value = [
            Report(
                category=Category(name="Road"),
                status=ReportStatus(value="Pending Approval"),
                created_at=datetime(2026, 5, 14, 10, 0),
            ),
            Report(
                category=Category(name="Road"),
                status=ReportStatus(value="Pending Approval"),
                created_at=datetime(2026, 5, 14, 12, 0),
            ),
            Report(
                category=Category(name="Lighting"),
                status=ReportStatus(value="Pending Approval"),
                created_at=datetime(2026, 5, 15, 9, 0),
            ),
        ]

        result = service.public_statistics()

        assert result["reports_by_category"] == {
            "Road": 2,
            "Lighting": 1,
        }

        assert result["total_reports"] == 3

    @pytest.mark.parametrize(
        ("reports", "expected_result"),
        [
            (
                [
                    Report(
                        category=Category(name="Road"),
                        status=ReportStatus(value="Pending Approval"),
                        reporter=User(
                            id=1,
                            username="alice",
                        ),
                    ),
                    Report(
                        category=Category(name="Road"),
                        status=ReportStatus(value="Resolved"),
                        reporter=User(
                            id=1,
                            username="alice",
                        ),
                    ),
                    Report(
                        category=Category(name="Lighting"),
                        status=ReportStatus(value="Resolved"),
                        reporter=User(
                            id=1,
                            username="alice",
                        ),
                    ),
                    Report(
                        category=Category(name="Waste"),
                        status=ReportStatus(value="Assigned"),
                        reporter=User(
                            id=2,
                            username="bob",
                        ),
                    ),
                    Report(
                        category=Category(name="Waste"),
                        status=ReportStatus(value="Resolved"),
                        reporter=User(
                            id=2,
                            username="bob",
                        ),
                    ),
                    Report(
                        category=Category(name="Road"),
                        status=ReportStatus(value="Rejected"),
                        reporter=None,
                    ),
                ],
                {
                    "reports_by_status": {
                        "Pending Approval": 1,
                        "Resolved": 3,
                        "Assigned": 1,
                        "Rejected": 1,
                    },
                    "reports_by_type": {
                        "Road": 3,
                        "Lighting": 1,
                        "Waste": 2,
                    },
                    "reports_by_type_and_status": {
                        "Road | Pending Approval": 1,
                        "Road | Resolved": 1,
                        "Lighting | Resolved": 1,
                        "Waste | Assigned": 1,
                        "Waste | Resolved": 1,
                        "Road | Rejected": 1,
                    },
                    "reports_by_reporter": {
                        "alice (1)": 3,
                        "bob (2)": 2,
                        "Deleted Citizen": 1,
                    },
                    "reports_by_reporter_and_type": {
                        "alice (1) | Road": 2,
                        "alice (1) | Lighting": 1,
                        "bob (2) | Waste": 2,
                        "Deleted Citizen | Road": 1,
                    },
                    "reports_by_reporter_type_and_status": {
                        "alice (1) | Road | Pending Approval": 1,
                        "alice (1) | Road | Resolved": 1,
                        "alice (1) | Lighting | Resolved": 1,
                        "bob (2) | Waste | Assigned": 1,
                        "bob (2) | Waste | Resolved": 1,
                        "Deleted Citizen | Road | Rejected": 1,
                    },
                    "top_1_percent_by_type": {
                        "Road": 2,
                        "Lighting": 1,
                    },
                    "top_5_percent_by_type": {
                        "Road": 2,
                        "Lighting": 1,
                    },
                },
            ),
            (
                [],
                {
                    "reports_by_status": {},
                    "reports_by_type": {},
                    "reports_by_type_and_status": {},
                    "reports_by_reporter": {},
                    "reports_by_reporter_and_type": {},
                    "reports_by_reporter_type_and_status": {},
                    "top_1_percent_by_type": {},
                    "top_5_percent_by_type": {},
                },
            ),
        ],
    )
    def test_admin_statistics(
        self,
        service,
        repository,
        reports,
        expected_result,
    ):
        repository.list_all.return_value = reports

        result = service.admin_statistics()

        repository.list_all.assert_called_once_with()

        assert result == expected_result

    def test_top_percent_breakdown_includes_requested_percentage_of_reporters(
        self,
        service,
    ):
        reports = [
            Report(
                category=Category(name="Road"),
                status=ReportStatus(value="Pending Approval"),
                reporter=User(
                    id=1,
                    username="alice",
                ),
            ),
            Report(
                category=Category(name="Road"),
                status=ReportStatus(value="Pending Approval"),
                reporter=User(
                    id=1,
                    username="alice",
                ),
            ),
            Report(
                category=Category(name="Lighting"),
                status=ReportStatus(value="Pending Approval"),
                reporter=User(
                    id=2,
                    username="bob",
                ),
            ),
            Report(
                category=Category(name="Waste"),
                status=ReportStatus(value="Pending Approval"),
                reporter=User(
                    id=3,
                    username="carla",
                ),
            ),
        ]

        result = service._top_percent_breakdown(
            reports,
            50,
        )

        assert result == {
            "Road": 2,
            "Lighting": 1,
        }