import pytest
from participium.services.report_service import ReportService


#todo: traforma date da stringa a datetime e status da stringa a enum
@pytest.mark.parametrize(
    "category_id, status, date_from, date_to, sort, expected_count",
    [
        # No filters
        (None, None, None, None, "desc", 5),  # PR1

        # Category filter
        (1, None, None, None, "desc", 2),  # PR2

        # Status filter
        (None, "Resolved", None, None, "desc", 1),  # PR3

        # Category + status
        (1, "Resolved", None, None, "desc", 1),  # PR4

        # Date from
        (None, None, "2026-04-10", None, "desc", 3),  # PR5

        # Date to
        (None, None, None, "2026-04-10", "desc", 3),  # PR6

        # Date interval
        (None, None, "2026-04-01", "2026-04-15", "desc", 2),  # PR7

        # Asc sort
        (None, None, None, None, "asc", 5),  # PR8

        # Empty results
        (999, None, None, None, "desc", 0),  # PR9

        # Status with no results
        (None, "Suspended", None, None, "desc", 0),  # PR10

        # Date interval empty
        (None, None, "2030-01-01", "2030-02-01", "desc", 0),  # PR11

        # Invalid interval (behavior check)
        (None, None, "2026-04-20", "2026-04-10", "desc", 0),  # PR12
    ],
)
def test_list_public_reports(category_id, status, date_from, date_to, sort, expected_count, setup_reports):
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