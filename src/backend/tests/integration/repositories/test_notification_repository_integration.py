from __future__ import annotations

from datetime import datetime, timedelta

import pytest

from participium.models.category import Category
from participium.models.enums import NotificationType, ReportStatus, Role
from participium.models.notification import Notification
from participium.models.report import Report
from participium.models.user import User
from participium.repositories.notification_repository import NotificationRepository
from tests.integration.fixtures import TestSession


@pytest.mark.integration
class TestNotificationRepository(TestSession):

    @pytest.fixture(autouse=True)
    def setup_repository(self, setup_session):
        self.repository = NotificationRepository(self.session)

    def test_add_persists_notification_and_get_by_id_returns_it(self):
        user = self._create_user("alice")

        notification = Notification(
            user_id=user.id,
            report_id=None,
            type=NotificationType.SYSTEM,
            title="System notice",
            body="Your account settings changed.",
            is_read=False,
        )

        returned = self.repository.add(notification)
        self.session.commit()

        assert returned is notification

        stored = self.repository.get_by_id(notification.id)

        assert stored is not None
        assert stored.user_id == user.id
        assert stored.type == NotificationType.SYSTEM
        assert stored.title == "System notice"
        assert stored.body == "Your account settings changed."
        assert stored.is_read is False

    def test_list_for_user_returns_only_user_notifications_newest_first(self):
        alice = self._create_user("alice")
        bob = self._create_user("bob")

        now = datetime(2026, 5, 13, 10, 0, 0)

        older = self._create_notification(
            user_id=alice.id,
            title="Older",
            created_at=now - timedelta(hours=1),
        )

        newer = self._create_notification(
            user_id=alice.id,
            title="Newer",
            created_at=now,
        )

        self._create_notification(
            user_id=bob.id,
            title="Bob notification",
            created_at=now + timedelta(hours=1),
        )

        notifications = self.repository.list_for_user(alice.id)

        assert [notification.id for notification in notifications] == [newer.id, older.id]

    def test_list_unread_message_notifications_filters_by_user_type_read_state_and_report(self):
        user = self._create_user("alice")
        other_user = self._create_user("bob")

        category = self._create_category()

        matching_report = self._create_report(
            user.id,
            category.id,
            title="Broken light",
        )

        other_report = self._create_report(
            user.id,
            category.id,
            title="Broken bench",
        )

        matching = self._create_notification(
            user_id=user.id,
            report_id=matching_report.id,
            notification_type=NotificationType.MESSAGE,
            title="New message",
            is_read=False,
        )

        self._create_notification(
            user_id=user.id,
            report_id=matching_report.id,
            notification_type=NotificationType.MESSAGE,
            title="Read message",
            is_read=True,
        )

        self._create_notification(
            user_id=user.id,
            report_id=matching_report.id,
            notification_type=NotificationType.STATUS_CHANGE,
            title="Status changed",
            is_read=False,
        )

        self._create_notification(
            user_id=user.id,
            report_id=other_report.id,
            notification_type=NotificationType.MESSAGE,
            title="Other report",
            is_read=False,
        )

        self._create_notification(
            user_id=other_user.id,
            report_id=matching_report.id,
            notification_type=NotificationType.MESSAGE,
            title="Other user",
            is_read=False,
        )

        notifications = self.repository.list_unread_message_notifications(
            user_id=user.id,
            report_id=matching_report.id,
        )

        assert notifications == [matching]

    def test_list_unread_message_notifications_without_report_id_returns_all_unread_messages_for_user(self):
        user = self._create_user("alice")

        category = self._create_category()

        report_1 = self._create_report(
            user.id,
            category.id,
            title="Broken light",
        )

        report_2 = self._create_report(
            user.id,
            category.id,
            title="Broken bench",
        )

        matching_1 = self._create_notification(
            user_id=user.id,
            report_id=report_1.id,
            notification_type=NotificationType.MESSAGE,
            title="Message 1",
            is_read=False,
        )

        matching_2 = self._create_notification(
            user_id=user.id,
            report_id=report_2.id,
            notification_type=NotificationType.MESSAGE,
            title="Message 2",
            is_read=False,
        )

        self._create_notification(
            user_id=user.id,
            report_id=report_1.id,
            notification_type=NotificationType.MESSAGE,
            title="Read message",
            is_read=True,
        )

        self._create_notification(
            user_id=user.id,
            report_id=report_1.id,
            notification_type=NotificationType.STATUS_CHANGE,
            title="Status change",
            is_read=False,
        )

        notifications = self.repository.list_unread_message_notifications(
            user_id=user.id,
            report_id=None,
        )

        assert notifications == [matching_1, matching_2]

    def test_delete_for_user_removes_only_that_users_notifications(self):
        alice = self._create_user("alice")
        bob = self._create_user("bob")

        self._create_notification(user_id=alice.id, title="Alice first")
        self._create_notification(user_id=alice.id, title="Alice second")

        bob_notification = self._create_notification(
            user_id=bob.id,
            title="Bob",
        )

        self.repository.delete_for_user(alice.id)
        self.session.commit()

        assert self.repository.list_for_user(alice.id) == []
        assert self.repository.list_for_user(bob.id) == [bob_notification]

    def _create_user(self, username: str) -> User:
        user = User(
            username=username,
            first_name=username.title(),
            last_name="Example",
            email=f"{username}@example.com",
            password_hash="hashed-password",
            role=Role.CITIZEN,
            is_active=True,
            is_email_verified=True,
        )

        self.session.add(user)
        self.session.commit()

        return user

    def _create_category(self) -> Category:
        category = Category(
            name="Roads",
            is_active=True,
        )

        self.session.add(category)
        self.session.commit()

        return category

    def _create_report(
        self,
        reporter_id: int,
        category_id: int,
        title: str,
    ) -> Report:
        report = Report(
            title=title,
            description="Description",
            latitude=45.4642,
            longitude=9.19,
            is_anonymous=False,
            status=ReportStatus.PENDING_APPROVAL,
            reporter_id=reporter_id,
            category_id=category_id,
        )

        self.session.add(report)
        self.session.commit()

        return report

    def _create_notification(
        self,
        user_id: int,
        title: str,
        report_id: int | None = None,
        notification_type: NotificationType = NotificationType.SYSTEM,
        is_read: bool = False,
        created_at: datetime | None = None,
    ) -> Notification:
        notification = Notification(
            user_id=user_id,
            report_id=report_id,
            type=notification_type,
            title=title,
            body=f"{title} body",
            is_read=is_read,
        )

        if created_at is not None:
            notification.created_at = created_at
            notification.updated_at = created_at

        self.session.add(notification)
        self.session.commit()

        return notification