from __future__ import annotations

import pytest
from datetime import datetime

from src.backend.participium.models.enums import ReportStatus
from src.backend.participium.services.report_service import ReportService


@pytest.mark.parametrize(
    "category_id, status, date_from, date_to, sort, expected_count",
    [
        # No filters
        (None, None, None, None, "desc", 5),  # PR1

        # Category filter
        (1, None, None, None, "desc", 2),  # PR2

        # Status filter
        (None, ReportStatus.RESOLVED, None, None, "desc", 1),  # PR3

        # Category + status
        (1, ReportStatus.RESOLVED, None, None, "desc", 1),  # PR4

        # Date from
        (None, None, datetime(2026, 4, 10), None, "desc", 3),  # PR5

        # Date to
        (None, None, None, datetime(2026, 4, 10), "desc", 3),  # PR6

        # Date interval
        (
            None,
            None,
            datetime(2026, 4, 1),
            datetime(2026, 4, 15),
            "desc",
            2,
        ),  # PR7

        # Asc sort
        (None, None, None, None, "asc", 5),  # PR8

        # Empty results
        (999, None, None, None, "desc", 0),  # PR9

        # Status with no results
        (None, ReportStatus.SUSPENDED, None, None, "desc", 0),  # PR10

        # Date interval empty
        (
            None,
            None,
            datetime(2030, 1, 1),
            datetime(2030, 2, 1),
            "desc",
            0,
        ),  # PR11

        # Invalid interval (behavior check)
        (
            None,
            None,
            datetime(2026, 4, 20),
            datetime(2026, 4, 10),
            "desc",
            0,
        ),  # PR12
    ],
)
def test_list_public_reports(
    category_id,
    status,
    date_from,
    date_to,
    sort,
    expected_count,
    setup_reports,
):
    service = ReportService()

    # setup_reports fixture should preload:
    # multiple reports with different categories, statuses and dates

    result = service.list_public_reports(
        category_id=category_id,
        status=status,
        date_from=date_from,
        date_to=date_to,
        sort=sort,
    )

    assert len(result) == expected_count