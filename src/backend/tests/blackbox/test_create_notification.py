from __future__ import annotations

import pytest
from participium.models.enums import NotificationType, Role
from participium.models.notification import Notification
from participium.models.report import Report
from participium.models.user import User
from participium.services.notification_service import NotificationService

@pytest.fixture
def notification_service():
    return NotificationService()

@pytest.fixture
def base_user():
    return User(
        id=1,
        username="testuser",
        first_name="Test",
        last_name="User",
        email="testuser@example.com",
        password_hash="hashedpassword",
        role=Role.CITIZEN,
        category_id=None,
        is_active=True,
        is_email_verified=True,
        email_notifications_enabled=True,
        profile_picture_path=None,
        category=None,
        reports=[],
        notifications=[],
        verification_tokens=[],
    )

@pytest.fixture
def base_report():
    return Report(
        id=42,
        title="Buca in strada",
    )

# @pytest.mark.skip(reason="Function for creating notifications, not already implemented")
@pytest.mark.parametrize("tc_id, has_user, has_report, expected_none, expected_has_report",
    [
        # CN-01 — valid user + report → Notification linked to report
        ("CN-01", True,  True,  False, True),
        # CN-02 — valid user, no report → Notification with no linked report
        ("CN-02", True,  False, False, False),
        # CN-03 — no user, report present → None
        ("CN-03", False, True,  True,  False),
        # CN-04 — no user, no report → None
        ("CN-04", False, False, True,  False),
    ],
    ids=["CN-01", "CN-02", "CN-03", "CN-04"],
    )
def test_create_notification(
    notification_service,
    base_user,
    base_report,
    tc_id,
    has_user,
    has_report,
    expected_none,
    expected_has_report,
):
    user = base_user if has_user else None
    report = base_report if has_report else None
    result = notification_service.create_notification(
        user=user,
        notification_type=NotificationType.REPORT_STATUS_CHANGED,
        title="Title",
        body="Body",
        report=report,
    )
    if expected_none:
        assert result is None, tc_id
    else:
        assert result is not None, tc_id
        assert isinstance(result, Notification), tc_id
        if expected_has_report:
            assert result.report is not None, tc_id
        else:
            assert result.report is None, tc_id
 















