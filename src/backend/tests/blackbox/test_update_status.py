from __future__ import annotations

from participium.services.report_service import ReportService
import pytest
from participium.models import ReportStatus

#TODO: crea istanze di user e non come stringhe
@pytest.mark.parametrize(
    "report_id, operator, next_status_value, note, expected_exception",
    [
        # Valid cases
        (1, "admin", "Assigned", None, None),  # US1
        (1, "operator_same_category", "In Progress", "Working", None),  # US2

        # Report not found
        (999, "admin", "Assigned", None, Exception),  # US3

        # Authorization errors
        (1, "operator_different_category", "In Progress", None, Exception),  # US4
        (1, "citizen", "Assigned", None, Exception),  # US5

        # Invalid status
        (1, "admin", "INVALID", None, Exception),  # US6

        # Invalid transition
        (1, "admin", "Resolved", None, Exception),  # US7 (from Pending)

        # Rejection with note
        (1, "admin", "Rejected", "Duplicate", None),  # US8

        # Rejection without note
        (1, "admin", "Rejected", None, Exception),  # US9

        # Self transition
        (2, "admin", "Assigned", None, None),  # US10

        # Terminal invalid transition
        (3, "admin", "In Progress", None, Exception),  # US11 (from Resolved)
    ],
)

#TODO: crea oggetti per user admin/operator e per status enum

def test_update_status(report_id, operator, next_status_value, note, expected_exception, setup_reports):
    service = ReportService()

    # setup_reports fixture should give you:
    # - report with id=1 in Pending Approval
    # - report with id=2 in Assigned
    # - report with id=3 in Resolved
    # - users: admin, operator_same_category, operator_different_category, citizen

    user = setup_reports.get_user(operator)

    if expected_exception:
        with pytest.raises(expected_exception):
            service.update_status(report_id, user, next_status_value, note)
    else:
        result = service.update_status(report_id, user, next_status_value, note)
        assert result.status == next_status_value