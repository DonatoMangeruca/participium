import pytest
from datetime import datetime
from types import SimpleNamespace
from unittest.mock import Mock

from participium.services.statistics_service import StatisticsService


ROAD = "Road"
LIGHTING = "Lighting"
WASTE = "Waste"

PENDING_APPROVAL = "Pending Approval"
RESOLVED = "Resolved"
ASSIGNED = "Assigned"
REJECTED = "Rejected"

ALICE_ID = 1
BOB_ID = 2
CARLA_ID = 3

ALICE_REPORTER = SimpleNamespace(id=ALICE_ID, username="alice")
BOB_REPORTER = SimpleNamespace(id=BOB_ID, username="bob")
CARLA_REPORTER = SimpleNamespace(id=CARLA_ID, username="carla")


@pytest.fixture
def repository():
    return Mock()


@pytest.fixture
def service(repository):
    return StatisticsService(repository)


def make_report(category, status=PENDING_APPROVAL, created_at=None, reporter=None):
    return SimpleNamespace(
        category=SimpleNamespace(name=category),
        status=SimpleNamespace(value=status),
        created_at=created_at or datetime(2026, 5, 14, 10, 0),
        reporter=reporter,
    )


def test_public_statistics_counts_public_reports_by_category_and_day_trend(service, repository):
    reports = [
        make_report(ROAD, created_at=datetime(2026, 5, 14, 10, 0)),
        make_report(ROAD, created_at=datetime(2026, 5, 14, 12, 0)),
        make_report(LIGHTING, created_at=datetime(2026, 5, 15, 9, 0)),
    ]
    repository.list_reports.return_value = reports

    result = service.public_statistics()

    repository.list_reports.assert_called_once_with(public_only=True)
    assert result == {
        "reports_by_category": {ROAD: 2, LIGHTING: 1},
        "trends": {"2026-05-14": 2, "2026-05-15": 1},
        "total_reports": 3,
    }


def test_public_statistics_aggregates_trends_by_week(service, repository):
    reports = [
        make_report(ROAD, created_at=datetime(2026, 1, 1, 10, 0)),
        make_report(LIGHTING, created_at=datetime(2026, 1, 4, 10, 0)),
        make_report(WASTE, created_at=datetime(2026, 1, 5, 10, 0)),
    ]
    repository.list_reports.return_value = reports

    result = service.public_statistics(granularity="week")

    assert result["trends"] == {"2026-W01": 2, "2026-W02": 1}


def test_public_statistics_aggregates_trends_by_month(service, repository):
    reports = [
        make_report(ROAD, created_at=datetime(2026, 5, 31, 10, 0)),
        make_report(LIGHTING, created_at=datetime(2026, 6, 1, 10, 0)),
    ]
    repository.list_reports.return_value = reports

    result = service.public_statistics(granularity="month")

    assert result["trends"] == {"2026-05": 1, "2026-06": 1}


def test_public_statistics_uses_day_trend_for_unknown_granularity(service, repository):
    reports = [make_report(ROAD, created_at=datetime(2026, 5, 14, 10, 0))]
    repository.list_reports.return_value = reports

    result = service.public_statistics(granularity="year")

    assert result["trends"] == {"2026-05-14": 1}


def test_admin_statistics_returns_all_private_breakdowns(service, repository):
    reports = [
        make_report(ROAD, PENDING_APPROVAL, reporter=ALICE_REPORTER),
        make_report(ROAD, RESOLVED, reporter=ALICE_REPORTER),
        make_report(LIGHTING, RESOLVED, reporter=ALICE_REPORTER),
        make_report(WASTE, ASSIGNED, reporter=BOB_REPORTER),
        make_report(WASTE, RESOLVED, reporter=BOB_REPORTER),
        make_report(ROAD, REJECTED, reporter=None),
    ]
    repository.list_all.return_value = reports

    result = service.admin_statistics()

    repository.list_all.assert_called_once_with()
    assert result == {
        "reports_by_status": {
            PENDING_APPROVAL: 1,
            RESOLVED: 3,
            ASSIGNED: 1,
            REJECTED: 1,
        },
        "reports_by_type": {ROAD: 3, LIGHTING: 1, WASTE: 2},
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
        "top_1_percent_by_type": {ROAD: 2, LIGHTING: 1},
        "top_5_percent_by_type": {ROAD: 2, LIGHTING: 1},
    }


def test_admin_statistics_returns_empty_breakdowns_when_no_reports_exist(service, repository):
    repository.list_all.return_value = []

    result = service.admin_statistics()

    assert result == {
        "reports_by_status": {},
        "reports_by_type": {},
        "reports_by_type_and_status": {},
        "reports_by_reporter": {},
        "reports_by_reporter_and_type": {},
        "reports_by_reporter_type_and_status": {},
        "top_1_percent_by_type": {},
        "top_5_percent_by_type": {},
    }


def test_top_percent_breakdown_includes_the_requested_percentage_of_reporters(service):
    reports = [
        make_report(ROAD, reporter=ALICE_REPORTER),
        make_report(ROAD, reporter=ALICE_REPORTER),
        make_report(LIGHTING, reporter=BOB_REPORTER),
        make_report(WASTE, reporter=CARLA_REPORTER),
    ]

    result = service._top_percent_breakdown(reports, 50)

    assert result == {ROAD: 2, LIGHTING: 1}
