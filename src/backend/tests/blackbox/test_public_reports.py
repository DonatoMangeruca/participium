from __future__ import annotations

from datetime import datetime
from unittest.mock import Mock

import pytest

from participium.models.enums import ReportStatus
from participium.models.report import Report
from participium.repositories.report_repository import ReportRepository
from participium.services.report_service import ReportService


@pytest.fixture
def report_repository_mock():
    return Mock(spec=ReportRepository)


@pytest.fixture
def report_service(report_repository_mock):
    session = Mock()
    category_repository = Mock()
    storage_service = Mock()
    notification_service = Mock()
    return ReportService(
        session=session,
        report_repository=report_repository_mock,
        category_repository=category_repository,
        storage_service=storage_service,
        notification_service=notification_service,
    )


@pytest.fixture
def public_reports():
    return [
        Report(
            id=1,
            title="Report 1",
            description="Old report",
            category_id=1,
            reporter_id=1,
            status=ReportStatus.PENDING_APPROVAL,
            created_at=datetime(2026, 4, 9),
            is_anonymous=False,
        ),
        Report(
            id=2,
            title="Report 2",
            description="Boundary report",
            category_id=1,
            reporter_id=1,
            status=ReportStatus.RESOLVED,
            created_at=datetime(2026, 4, 10),
            is_anonymous=False,
        ),
        Report(
            id=3,
            title="Report 3",
            description="Inside interval",
            category_id=2,
            reporter_id=2,
            status=ReportStatus.ASSIGNED,
            created_at=datetime(2026, 4, 11),
            is_anonymous=True,
        ),
        Report(
            id=4,
            title="Report 4",
            description="Later report",
            category_id=2,
            reporter_id=2,
            status=ReportStatus.IN_PROGRESS,
            created_at=datetime(2026, 4, 20),
            is_anonymous=False,
        ),
        Report(
            id=5,
            title="Report 5",
            description="Very old report",
            category_id=3,
            reporter_id=3,
            status=ReportStatus.REJECTED,
            created_at=datetime(2026, 3, 30),
            is_anonymous=False,
        ),
    ]


@pytest.mark.parametrize(
    "category_id, status, date_from, date_to, sort, expected_count",
    [
        (None, None, None, None, "desc", 5),
        (1, None, None, None, "desc", 2),
        (1, None, None, None, "DESC", 2),
        (None, ReportStatus.RESOLVED, None, None, "desc", 1),
        (1, ReportStatus.RESOLVED, None, None, "desc", 1),
        (None, None, datetime(2026, 4, 10), None, "desc", 3),
        (None, None, None, datetime(2026, 4, 10), "desc", 3),
        (None, None, datetime(2026, 4, 10), datetime(2026, 4, 11), "desc", 2),
        (None, None, None, None, "asc", 5),
        (999, None, None, None, "desc", 0),
        (None, ReportStatus.SUSPENDED, None, None, "desc", 0),
        (None, None, datetime(2030, 1, 1), datetime(2030, 2, 1), "desc", 0),
        (None, None, datetime(2026, 4, 20), datetime(2026, 4, 10), "desc", 0),
    ],
)
def test_list_public_reports(
    report_service,
    report_repository_mock,
    public_reports,
    category_id,
    status,
    date_from,
    date_to,
    sort,
    expected_count,
):
    def fake_list_public_reports(
        category_id=None,
        status=None,
        date_from=None,
        date_to=None,
        sort="desc",
    ):
        result = public_reports

        if date_from is not None and date_to is not None and date_from > date_to:
            return []

        if category_id is not None:
            result = [report for report in result if report.category_id == category_id]

        if status is not None:
            result = [report for report in result if report.status == status]

        if date_from is not None:
            result = [report for report in result if report.created_at >= date_from]

        if date_to is not None:
            result = [report for report in result if report.created_at <= date_to]

        return sorted(
            result,
            key=lambda report: report.created_at,
            reverse=(sort.lower() == "desc"),
        )

    report_repository_mock.list_reports.side_effect = lambda **kwargs: fake_list_public_reports(
        category_id=kwargs.get("category_id"),
        status=kwargs.get("status"),
        date_from=kwargs.get("date_from"),
        date_to=kwargs.get("date_to"),
        sort=kwargs.get("sort", "desc"),
    )

    result = report_service.list_public_reports(
        category_id=category_id,
        status=status,
        date_from=date_from,
        date_to=date_to,
        sort=sort,
    )

    assert len(result) == expected_count

    if len(result) > 1:
        dates = [r.created_at for r in result]
        assert dates == sorted(dates, reverse=(sort.lower() == "desc"))