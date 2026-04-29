from __future__ import annotations
import pytest
from src.backend.participium.services.report_service import ReportService
from src.backend.participium.models.enums import Role, ReportStatus
from src.backend.participium.models.user import User

ADMIN_USER = User(
    id=1,
    username="admin",
    email="admin@test.com",
    role=Role.ADMIN,
)

OPERATOR_SAME_CATEGORY = User(
    id=2,
    username="operator_same_category",
    email="operator1@test.com",
    role=Role.OPERATOR,
    category_id=1,
)

OPERATOR_DIFFERENT_CATEGORY = User(
    id=3,
    username="operator_different_category",
    email="operator2@test.com",
    role=Role.OPERATOR,
    category_id=2,
)

CITIZEN_USER = User(
    id=4,
    username="citizen",
    email="citizen@test.com",
    role=Role.CITIZEN,
)

@pytest.mark.parametrize(
    "report_id, operator, next_status_value, note, expected_exception",
    [
        # Valid cases
        (1, ADMIN_USER, ReportStatus.ASSIGNED, None, None),  # US1
        (1, OPERATOR_SAME_CATEGORY, ReportStatus.IN_PROGRESS, "Working", None),  # US2

        # Report not found
        (999, ADMIN_USER, ReportStatus.ASSIGNED, None, Exception),  # US3

        # Authorization errors
        (1, OPERATOR_DIFFERENT_CATEGORY, ReportStatus.IN_PROGRESS, None, Exception),  # US4
        (1, CITIZEN_USER, ReportStatus.ASSIGNED, None, Exception),  # US5

        # Invalid status
        (1, ADMIN_USER, "INVALID", None, Exception),  # US6

        # Invalid transition
        (1, ADMIN_USER, ReportStatus.RESOLVED, None, Exception),  # US7

        # Rejection with note
        (1, ADMIN_USER, ReportStatus.REJECTED, "Duplicate", None),  # US8

        # Rejection without note
        (1, ADMIN_USER, ReportStatus.REJECTED, None, Exception),  # US9

        # Self transition
        (2, ADMIN_USER, ReportStatus.ASSIGNED, None, None),  # US10

        # Terminal invalid transition
        (3, ADMIN_USER, ReportStatus.IN_PROGRESS, None, Exception),  # US11
    ],
)


def test_update_status(report_id, operator, next_status_value, note, expected_exception):
    service = ReportService()

    if expected_exception:
        with pytest.raises(expected_exception):
            service.update_status(report_id, operator, next_status_value, note)
    else:
        result = service.update_status(report_id, operator, next_status_value, note)
        assert result.status == next_status_value

#TODO: devo creare fixture con report esistenti?