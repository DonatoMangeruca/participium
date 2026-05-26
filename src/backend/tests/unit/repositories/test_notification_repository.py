import pytest
from unittest.mock import Mock

from participium.models.enums import NotificationType
from participium.models.notification import Notification
from participium.repositories.notification_repository import NotificationRepository
from tests.unit.fixtures import session_mock


@pytest.mark.unit
class TestNotificationRepository:
    @pytest.fixture
    def notification_repository(self, session_mock):
        return NotificationRepository(session_mock)

    def test_add(self, notification_repository, session_mock):
        notification = Notification(
            user_id=1,
            type=NotificationType.MESSAGE,
        )

        result = notification_repository.add(notification)

        session_mock.add.assert_called_once_with(notification)
        assert result == notification

    def test_get_by_id(self, notification_repository, session_mock):
        notification = Notification(
            id=1,
            user_id=1,
            type=NotificationType.MESSAGE,
        )

        session_mock.get.return_value = notification

        result = notification_repository.get_by_id(1)

        session_mock.get.assert_called_once_with(Notification, 1)
        assert result == notification

    def test_list_for_user(self, notification_repository, session_mock):
        notifications = [
            Notification(
                id=1,
                user_id=1,
                type=NotificationType.MESSAGE,
            ),
            Notification(
                id=1,
                user_id=2,
                type=NotificationType.MESSAGE,
            ),
        ]

        session_mock.scalars.return_value = notifications

        result = notification_repository.list_for_user(1)

        session_mock.scalars.assert_called_once()
        assert result == notifications

    def test_list_unread_message_notifications(
        self,
        notification_repository,
        session_mock,
    ):
        notifications = [
            Notification(
                id=1,
                user_id=1,
                report_id=10,
                type=NotificationType.MESSAGE,
                is_read=False,
            ),
            Notification(
                id=2,
                user_id=1,
                report_id=10,
                type=NotificationType.MESSAGE,
                is_read=True,
            ),
        ]

        session_mock.scalars.return_value = [notifications[0]]

        result = notification_repository.list_unread_message_notifications(
            user_id=1,
        )

        session_mock.scalars.assert_called_once()
        assert result == [notifications[0]]

    def test_list_unread_message_notifications_with_report_id(
        self,
        notification_repository,
        session_mock,
    ):
        notifications = [
            Notification(
                id=1,
                user_id=1,
                report_id=10,
                type=NotificationType.MESSAGE,
                is_read=False,
            ),
            Notification(
                id=2,
                user_id=1,
                report_id=10,
                type=NotificationType.MESSAGE,
                is_read=True,
            ),
        ]

        session_mock.scalars.return_value = [notifications[0]]

        result = notification_repository.list_unread_message_notifications(
            user_id=1,
            report_id=10,
        )

        session_mock.scalars.assert_called_once()
        assert result == [notifications[0]]

    def test_delete_for_user(self, notification_repository, session_mock):
        notifications = [
            Notification(
                id=1,
                user_id=1,
                type=NotificationType.MESSAGE,
            ),
            Notification(
                id=2,
                user_id=1,
                type=NotificationType.MESSAGE,
            ),
        ]

        notification_repository.list_for_user = Mock(
            return_value=notifications,
        )

        notification_repository.delete_for_user(1)

        notification_repository.list_for_user.assert_called_once_with(1)

        session_mock.delete.assert_any_call(notifications[0])
        session_mock.delete.assert_any_call(notifications[1])

        assert session_mock.delete.call_count == 2