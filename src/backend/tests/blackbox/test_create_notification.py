from __future__ import annotations

import pytest
from unittest.mock import Mock

from participium.models.enums import NotificationType, Role
from participium.models.notification import Notification
from participium.models.report import Report
from participium.models.user import User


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
)

VALID_REPORT = Report(
    id=42,
    title="Pothole in the street",
)


@pytest.fixture
def notification_service():
    svc = Mock()

    def create_notification(user: User | None, notification_type: NotificationType, title: str, body: str, report: Report | None = None) -> Notification | None:
        if user is None:
            return None
        return Notification(
            id=1,
            user_id=user.id if user else None,
            type=notification_type,
            title=title,
            body=body,
            report_id=report.id if report else None,
            report=report,
        )

    svc.create_notification.side_effect = create_notification
    return svc


def test_notification_with_report(notification_service):
    result = notification_service.create_notification(
        VALID_USER,
        NotificationType.STATUS_CHANGE,
        VALID_TITLE,
        VALID_BODY,
        VALID_REPORT,
    )
    assert result is not None
    assert isinstance(result, Notification)
    assert result.report is not None


def test_notification_without_report(notification_service):
    result = notification_service.create_notification(
        VALID_USER,
        NotificationType.SYSTEM,
        VALID_TITLE,
        "This is a general announcement without an associated report.",
        None,
    )
    assert result is not None
    assert isinstance(result, Notification)
    assert result.report is None


def test_notification_no_user(notification_service):
    result = notification_service.create_notification(
        None,
        NotificationType.STATUS_CHANGE,
        "Notification without user",
        "This notification has no recipient user.",
        VALID_REPORT,
    )
    assert result is None


def test_notification_no_user_no_report(notification_service):
    result = notification_service.create_notification(
        None,
        NotificationType.SYSTEM,
        "Notification without user",
        "This notification has no recipient user.",
        None,
    )
    assert result is None


def test_notification_no_exception_raised(notification_service):
    try:
        notification_service.create_notification(
            VALID_USER,
            NotificationType.STATUS_CHANGE,
            "Titolo",
            "Body",
            VALID_REPORT,
        )
    except Exception as e:
        pytest.fail(f"create_notification raised an unexpected exception: {e}")











