# Structural tests for NotificationService.notify_status_change belong here.
# The current runnable smoke check is kept in test_wb_task06_smoke.py.
from __future__ import annotations

import pytest
from unittest.mock import Mock

from participium.services.notification_service import NotificationService
from participium.repositories.notification_repository import NotificationRepository
from participium.models.notification import NotificationType
from participium.models.user import User
from participium.models.report import Report

pytestmark = pytest.mark.whitebox


@pytest.fixture
def notification_repository_mock():
    return Mock(spec=NotificationRepository)


@pytest.fixture
def notification_service(notification_repository_mock):
    service = NotificationService(notification_repository=notification_repository_mock)
    service.create_notification = Mock()
    return service


def _user(user_id: int):
    user = Mock(spec=User)
    user.id = user_id
    return user


@pytest.fixture
def report():
    report = Mock(spec=Report)
    report.id = 10
    return report


def test_empty_recipients(notification_service, report):
    notification_service.notify_status_change([], report, "Body")

    notification_service.create_notification.assert_not_called()


def test_recipient_none_is_skipped(notification_service, report):
    notification_service.notify_status_change([None], report, "Body")

    notification_service.create_notification.assert_not_called()


def test_single_valid_recipient_creates_notification(notification_service, report):
    user = _user(1)

    notification_service.notify_status_change([user], report, "Body")

    notification_service.create_notification.assert_called_once_with(
        user,
        NotificationType.STATUS_CHANGE,
        "Report #10 status updated",
        "Body",
        report=report,
    )


def test_duplicate_recipient_is_skipped(notification_service, report):
    user = _user(1)

    notification_service.notify_status_change([user, user], report, "Body")

    notification_service.create_notification.assert_called_once_with(
        user,
        NotificationType.STATUS_CHANGE,
        "Report #10 status updated",
        "Body",
        report=report,
    )


def test_multiple_recipients_none_and_duplicates(notification_service, report):
    user_1 = _user(1)
    user_2 = _user(2)

    notification_service.notify_status_change(
        [None, user_1, user_1, user_2, None],
        report,
        "Body",
    )

    assert notification_service.create_notification.call_count == 2

    notification_service.create_notification.assert_any_call(
        user_1,
        NotificationType.STATUS_CHANGE,
        "Report #10 status updated",
        "Body",
        report=report,
    )

    notification_service.create_notification.assert_any_call(
        user_2,
        NotificationType.STATUS_CHANGE,
        "Report #10 status updated",
        "Body",
        report=report,
    )