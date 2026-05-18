import pytest
from types import SimpleNamespace
from unittest.mock import Mock

from participium.core.exceptions import AuthorizationError, NotFoundError
from participium.models.enums import NotificationType
from participium.services.notification_service import NotificationService


USER_ID = 1
OTHER_USER_ID = 2
REPORT_ID = 10
NOTIFICATION_ID = 20

USER_EMAIL = "alice@example.com"
TITLE = "Notification title"
BODY = "Notification body"
SENDER_NAME = "Operator"
MESSAGE_BODY = "Please add more details"


@pytest.fixture
def session():
    return Mock()


@pytest.fixture
def notification_repository():
    return Mock()


@pytest.fixture
def email_gateway():
    return Mock()


@pytest.fixture
def service(session, notification_repository, email_gateway):
    return NotificationService(session, notification_repository, email_gateway)


def make_user(user_id=USER_ID, email_notifications_enabled=True):
    return SimpleNamespace(
        id=user_id,
        email=USER_EMAIL,
        email_notifications_enabled=email_notifications_enabled,
    )


def make_report(report_id=REPORT_ID):
    return SimpleNamespace(id=report_id)


def make_notification(notification_id=NOTIFICATION_ID, user_id=USER_ID, report_id=REPORT_ID, is_read=False):
    return SimpleNamespace(
        id=notification_id,
        user_id=user_id,
        report_id=report_id,
        is_read=is_read,
    )


def test_create_notification_returns_none_when_user_is_none(service, notification_repository, email_gateway):
    result = service.create_notification(None, NotificationType.SYSTEM, TITLE, BODY)

    assert result is None
    notification_repository.add.assert_not_called()
    email_gateway.send.assert_not_called()


def test_create_notification_persists_notification_and_sends_email(
    service,
    notification_repository,
    email_gateway,
):
    user = make_user()
    report = make_report()

    result = service.create_notification(user, NotificationType.STATUS_CHANGE, TITLE, BODY, report)

    notification_repository.add.assert_called_once_with(result)
    email_gateway.send.assert_called_once_with(USER_EMAIL, TITLE, BODY)
    assert result.user_id == USER_ID
    assert result.report_id == REPORT_ID
    assert result.type == NotificationType.STATUS_CHANGE
    assert result.title == TITLE
    assert result.body == BODY
    assert result.is_read is False


def test_create_notification_without_report_sets_null_report_id(service, notification_repository):
    user = make_user()

    result = service.create_notification(user, NotificationType.SYSTEM, TITLE, BODY)

    notification_repository.add.assert_called_once_with(result)
    assert result.report_id is None


def test_create_notification_does_not_send_email_when_user_disabled_notifications(
    service,
    email_gateway,
):
    user = make_user(email_notifications_enabled=False)

    service.create_notification(user, NotificationType.SYSTEM, TITLE, BODY)

    email_gateway.send.assert_not_called()


def test_create_notification_swallows_email_delivery_errors(service, email_gateway):
    user = make_user()
    email_gateway.send.side_effect = Exception("SMTP unavailable")

    result = service.create_notification(user, NotificationType.SYSTEM, TITLE, BODY)

    assert result.user_id == USER_ID
    email_gateway.send.assert_called_once_with(USER_EMAIL, TITLE, BODY)


def test_notify_status_change_skips_null_and_duplicate_recipients(service):
    alice = make_user(USER_ID)
    duplicate_alice = make_user(USER_ID)
    bob = make_user(OTHER_USER_ID)
    report = make_report()
    service.create_notification = Mock()

    service.notify_status_change([None, alice, duplicate_alice, bob], report, BODY)

    assert service.create_notification.call_count == 2
    service.create_notification.assert_any_call(
        alice,
        NotificationType.STATUS_CHANGE,
        f"Report #{REPORT_ID} status updated",
        BODY,
        report=report,
    )
    service.create_notification.assert_any_call(
        bob,
        NotificationType.STATUS_CHANGE,
        f"Report #{REPORT_ID} status updated",
        BODY,
        report=report,
    )


def test_notify_new_message_creates_message_notification(service):
    recipient = make_user()
    report = make_report()
    service.create_notification = Mock()

    service.notify_new_message(recipient, report, SENDER_NAME, MESSAGE_BODY)

    service.create_notification.assert_called_once_with(
        recipient,
        NotificationType.MESSAGE,
        f"New message on report #{REPORT_ID}",
        f"{SENDER_NAME}: {MESSAGE_BODY}",
        report=report,
    )


def test_list_notifications_delegates_to_repository(service, notification_repository):
    notifications = [make_notification()]
    notification_repository.list_for_user.return_value = notifications

    result = service.list_notifications(USER_ID)

    notification_repository.list_for_user.assert_called_once_with(USER_ID)
    assert result == notifications


def test_count_unread_message_notifications_by_report_counts_only_notifications_with_report(
    service,
    notification_repository,
):
    notification_repository.list_unread_message_notifications.return_value = [
        make_notification(report_id=REPORT_ID),
        make_notification(report_id=REPORT_ID),
        make_notification(report_id=11),
        make_notification(report_id=None),
    ]

    result = service.count_unread_message_notifications_by_report(USER_ID)

    notification_repository.list_unread_message_notifications.assert_called_once_with(user_id=USER_ID)
    assert result == {REPORT_ID: 2, 11: 1}


def test_mark_report_message_notifications_as_read_marks_notifications_and_commits(
    service,
    notification_repository,
    session,
):
    notifications = [
        make_notification(report_id=REPORT_ID, is_read=False),
        make_notification(report_id=REPORT_ID, is_read=False),
    ]
    notification_repository.list_unread_message_notifications.return_value = notifications

    result = service.mark_report_message_notifications_as_read(USER_ID, REPORT_ID)

    notification_repository.list_unread_message_notifications.assert_called_once_with(
        user_id=USER_ID,
        report_id=REPORT_ID,
    )
    assert result == 2
    assert all(notification.is_read for notification in notifications)
    session.commit.assert_called_once_with()


def test_mark_report_message_notifications_as_read_does_not_commit_when_empty(
    service,
    notification_repository,
    session,
):
    notification_repository.list_unread_message_notifications.return_value = []

    result = service.mark_report_message_notifications_as_read(USER_ID, REPORT_ID)

    assert result == 0
    session.commit.assert_not_called()


def test_get_user_notification_returns_notification_for_owner(service, notification_repository):
    notification = make_notification(user_id=USER_ID)
    notification_repository.get_by_id.return_value = notification

    result = service.get_user_notification(USER_ID, NOTIFICATION_ID)

    notification_repository.get_by_id.assert_called_once_with(NOTIFICATION_ID)
    assert result == notification


def test_get_user_notification_raises_not_found_when_notification_does_not_exist(
    service,
    notification_repository,
):
    notification_repository.get_by_id.return_value = None

    with pytest.raises(NotFoundError):
        service.get_user_notification(USER_ID, NOTIFICATION_ID)


def test_get_user_notification_raises_authorization_error_for_another_user(
    service,
    notification_repository,
):
    notification_repository.get_by_id.return_value = make_notification(user_id=OTHER_USER_ID)

    with pytest.raises(AuthorizationError):
        service.get_user_notification(USER_ID, NOTIFICATION_ID)


def test_mark_as_read_sets_flag_and_commits(service, session):
    notification = make_notification(is_read=False)

    result = service.mark_as_read(notification)

    assert result == notification
    assert notification.is_read is True
    session.commit.assert_called_once_with()
