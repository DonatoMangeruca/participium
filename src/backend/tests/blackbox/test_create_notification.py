from __future__ import annotations

import pytest
from unittest.mock import Mock

from tests.unit.fixtures import session_mock

from participium.models.enums import NotificationType
from participium.models.notification import Notification
from participium.models.report import Report
from participium.models.user import User
from participium.services.notification_service import NotificationService


VALID_TITLE = "Report update"
VALID_BODY = "Your report status has been updated."

VALID_USER = User(
    id=1,
    username="testuser",
    first_name="Test",
    last_name="User",
    email="testuser@example.com",
    password_hash="hashedpassword",
    is_active=True,
    is_email_verified=True,
    email_notifications_enabled=True,
)

VALID_REPORT = Report(
    id=42,
    title="Pothole in the street",
)


@pytest.fixture
def notification_repository():
    return Mock()


@pytest.fixture
def email_gateway():
    return Mock()


@pytest.fixture
def notification_service(session_mock, notification_repository, email_gateway):
    return NotificationService(session_mock, notification_repository, email_gateway)


@pytest.mark.parametrize(
    ("user", "notification_type", "title", "body", "report", "expected_result"),
    (
        (VALID_USER, NotificationType.STATUS_CHANGE, VALID_TITLE, VALID_BODY, VALID_REPORT, True),
        (VALID_USER, NotificationType.SYSTEM, VALID_TITLE, "This is a general announcement without an associated report.", None, True),
        (None, NotificationType.STATUS_CHANGE, "Notification without user", "This notification has no recipient user.", VALID_REPORT, False),
        (None, NotificationType.SYSTEM, "Notification without user", "This notification has no recipient user.", None, False),
    ),
)
def test_create_notification(
    notification_service,
    user,
    notification_type,
    title,
    body,
    report,
    expected_result,
):
    result = notification_service.create_notification(
        user=user,
        notification_type=notification_type,
        title=title,
        body=body,
        report=report,
    )

    if not expected_result:
        assert result is None
        return

    assert result is not None
    assert isinstance(result, Notification)
    assert result.user_id == user.id
    assert result.report_id == (report.id if report else None)
    assert result.type == notification_type
    assert result.title == title
    assert result.body == body
    assert result.is_read is False


def test_notification_no_exception_raised(notification_service):
    try:
        notification_service.create_notification(
            VALID_USER,
            NotificationType.STATUS_CHANGE,
            "Titolo",
            "Body",
            VALID_REPORT,
        )
    except Exception as exc:
        pytest.fail(f"create_notification raised an unexpected exception: {exc}")











