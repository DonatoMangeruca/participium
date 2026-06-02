from __future__ import annotations

import pytest
from unittest.mock import Mock

from participium.core.exceptions import AuthorizationError, NotFoundError, ValidationError
from participium.services.report_service import ReportService
from participium.repositories.report_repository import ReportRepository
from participium.models.report import Report
from participium.models.user import User
from participium.models.enums import Role, ReportStatus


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
def pending_report():
    return Report(
        id=1,
        title="Broken streetlight",
        description="The streetlight is not working",
        category_id=1,
        reporter_id=4,
        status=ReportStatus.PENDING_APPROVAL,
    )


@pytest.fixture
def assigned_report():
    return Report(
        id=2,
        title="Damaged road",
        description="There is a hole in the road",
        category_id=1,
        reporter_id=4,
        status=ReportStatus.ASSIGNED,
    )


@pytest.fixture
def resolved_report():
    return Report(
        id=3,
        title="Resolved report",
        description="Already resolved",
        category_id=1,
        reporter_id=4,
        status=ReportStatus.RESOLVED,
    )


@pytest.mark.parametrize(
    "report_id, operator, next_status_value, note, expected_exception",
    [
        # Valid cases
        (1, ADMIN_USER, ReportStatus.ASSIGNED, None, None),
        (2, OPERATOR_SAME_CATEGORY, ReportStatus.IN_PROGRESS, "Working", None),

        # Report not found
        (999, ADMIN_USER, ReportStatus.ASSIGNED, None, NotFoundError),

        # Authorization errors
        (1, OPERATOR_DIFFERENT_CATEGORY, ReportStatus.IN_PROGRESS, None, AuthorizationError),
        (1, CITIZEN_USER, ReportStatus.ASSIGNED, None, AuthorizationError),

        # Invalid status
        (1, ADMIN_USER, "INVALID", None, ValidationError),

        # Invalid transition
        (1, ADMIN_USER, ReportStatus.RESOLVED, None, ValidationError),

        # Rejection with note
        (1, ADMIN_USER, ReportStatus.REJECTED, "Duplicate", None),

        # Rejection without note
        (1, ADMIN_USER, ReportStatus.REJECTED, None, ValidationError),

        # Self transition
        (2, ADMIN_USER, ReportStatus.ASSIGNED, None, None),

        # Terminal invalid transition
        (3, ADMIN_USER, ReportStatus.IN_PROGRESS, None, ValidationError),
    
        # USB3: null status value
        (1, ADMIN_USER, None, None, ValidationError),
        
        # USB4: minimum rejection note
        (1, ADMIN_USER, ReportStatus.REJECTED, "r", None),
        
        # USB5: empty rejection note
        (1, ADMIN_USER, ReportStatus.REJECTED, "", ValidationError),
    ],
)
def test_update_status(
    report_service,
    report_repository_mock,
    pending_report,
    assigned_report,
    resolved_report,
    report_id,
    operator,
    next_status_value,
    note,
    expected_exception,
):
    reports_by_id = {
        1: pending_report,
        2: assigned_report,
        3: resolved_report,
    }

    report_repository_mock.get_by_id.side_effect = lambda report_id: reports_by_id.get(report_id)

    if expected_exception:
        with pytest.raises(expected_exception):
            report_service.update_status(
                report_id=report_id,
                operator=operator,
                next_status_value=next_status_value,
                note=note,
            )
    else:
        result = report_service.update_status(
            report_id=report_id,
            operator=operator,
            next_status_value=next_status_value,
            note=note,
        )

        assert result.status == next_status_value
        report_repository_mock.add_status_entry.assert_called()