from __future__ import annotations

from datetime import datetime, timedelta

import pytest

from participium.core.exceptions import AuthorizationError, NotFoundError
from participium.models.category import Category
from participium.models.enums import NotificationType, ReportStatus, Role
from participium.models.notification import Notification
from participium.models.report import Report
from participium.models.user import User
from participium.repositories.notification_repository import NotificationRepository
from participium.services.notification_service import NotificationService

from tests.integration.fixtures import TestSession


class FakeEmailGateway:
    def __init__(self):
        self.sent_messages = []

    def send(self, recipient: str, subject: str, body: str) -> None:
        self.sent_messages.append((recipient, subject, body))


@pytest.mark.integration
class TestNotificationService(TestSession):
    @pytest.fixture(autouse=True)
    def setup_service(self, setup_session):
        self.repository = NotificationRepository(self.session)
        self.email_gateway = FakeEmailGateway()
        self.service = NotificationService(
            self.session,
            self.repository,
            self.email_gateway,
        )

    def test_create_notification_persists_notification_and_sends_email_when_enabled(self):
        user = self._create_user("alice", email_notifications_enabled=True)
        report = self._create_report(user.id, self._create_category().id)

        notification = self.service.create_notification(
            user=user,
            notification_type=NotificationType.STATUS_CHANGE,
            title="Status updated",
            body="Your report changed status.",
            report=report,
        )
        self.session.commit()

        assert notification is not None
        stored = self.repository.get_by_id(notification.id)
        assert stored is not None
        assert stored.user_id == user.id
        assert stored.report_id == report.id
        assert stored.type == NotificationType.STATUS_CHANGE
        assert stored.title == "Status updated"
        assert stored.body == "Your report changed status."
        assert stored.is_read is False
        assert self.email_gateway.sent_messages == [
            ("alice@example.com", "Status updated", "Your report changed status.")
        ]

    def test_create_notification_returns_none_for_missing_user(self):
        notification = self.service.create_notification(
            user=None,
            notification_type=NotificationType.SYSTEM,
            title="Ignored",
            body="No recipient.",
        )

        assert notification is None
        assert self.email_gateway.sent_messages == []

    def test_notify_status_change_skips_none_and_duplicate_recipients(self):
        user = self._create_user("alice")
        report = self._create_report(user.id, self._create_category().id)

        self.service.notify_status_change(
            recipients=[None, user, user],
            report=report,
            body="The report is now in progress.",
        )
        self.session.commit()

        notifications = self.repository.list_for_user(user.id)
        assert len(notifications) == 1
        assert notifications[0].type == NotificationType.STATUS_CHANGE
        assert notifications[0].report_id == report.id
        assert notifications[0].title == f"Report #{report.id} status updated"
        assert notifications[0].body == "The report is now in progress."

    def test_notify_new_message_creates_message_notification(self):
        user = self._create_user("alice")
        report = self._create_report(user.id, self._create_category().id)

        self.service.notify_new_message(
            recipient=user,
            report=report,
            sender_name="Operator",
            body="Can you add more details?",
        )
        self.session.commit()

        notifications = self.repository.list_for_user(user.id)
        assert len(notifications) == 1
        assert notifications[0].type == NotificationType.MESSAGE
        assert notifications[0].report_id == report.id
        assert notifications[0].title == f"New message on report #{report.id}"
        assert notifications[0].body == "Operator: Can you add more details?"

    def test_list_notifications_returns_user_notifications_newest_first(self):
        alice = self._create_user("alice")
        bob = self._create_user("bob")
        now = datetime(2026, 5, 13, 10, 0, 0)

        older = self._create_notification(
            user_id=alice.id,
            title="Older",
            created_at=now - timedelta(minutes=5),
        )
        newer = self._create_notification(
            user_id=alice.id,
            title="Newer",
            created_at=now,
        )

        self._create_notification(
            user_id=bob.id,
            title="Bob",
            created_at=now + timedelta(minutes=5),
        )

        notifications = self.service.list_notifications(alice.id)

        assert [notification.id for notification in notifications] == [
            newer.id,
            older.id,
        ]

    def test_count_unread_message_notifications_by_report_counts_only_unread_messages_with_report(self):
        user = self._create_user("alice")
        category = self._create_category()
        first_report = self._create_report(user.id, category.id, title="Broken light")
        second_report = self._create_report(user.id, category.id, title="Broken bench")

        self._create_notification(user.id, "First message", first_report.id, NotificationType.MESSAGE)
        self._create_notification(user.id, "Second message", first_report.id, NotificationType.MESSAGE)
        self._create_notification(user.id, "Other report", second_report.id, NotificationType.MESSAGE)

        self._create_notification(
            user.id,
            "Read message",
            first_report.id,
            NotificationType.MESSAGE,
            is_read=True,
        )

        self._create_notification(user.id, "Status", first_report.id, NotificationType.STATUS_CHANGE)
        self._create_notification(user.id, "No report", None, NotificationType.MESSAGE)

        counts = self.service.count_unread_message_notifications_by_report(user.id)

        assert counts == {
            first_report.id: 2,
            second_report.id: 1,
        }

    def test_mark_report_message_notifications_as_read_marks_only_matching_notifications(self):
        user = self._create_user("alice")
        category = self._create_category()
        report = self._create_report(user.id, category.id, title="Broken light")
        other_report = self._create_report(user.id, category.id, title="Broken bench")

        matching = self._create_notification(
            user.id,
            "Message",
            report.id,
            NotificationType.MESSAGE,
        )

        other_report_notification = self._create_notification(
            user.id,
            "Other report",
            other_report.id,
            NotificationType.MESSAGE,
        )

        status_notification = self._create_notification(
            user.id,
            "Status",
            report.id,
            NotificationType.STATUS_CHANGE,
        )

        updated_count = self.service.mark_report_message_notifications_as_read(
            user.id,
            report.id,
        )

        assert updated_count == 1
        assert matching.is_read is True
        assert other_report_notification.is_read is False
        assert status_notification.is_read is False

    def test_get_user_notification_returns_owned_notification(self):
        user = self._create_user("alice")
        notification = self._create_notification(user.id, "Owned")

        result = self.service.get_user_notification(user.id, notification.id)

        assert result == notification

    def test_get_user_notification_raises_when_missing_or_owned_by_another_user(self):
        alice = self._create_user("alice")
        bob = self._create_user("bob")
        bob_notification = self._create_notification(bob.id, "Bob")

        with pytest.raises(NotFoundError):
            self.service.get_user_notification(alice.id, 999)

        with pytest.raises(AuthorizationError):
            self.service.get_user_notification(alice.id, bob_notification.id)

    def test_mark_as_read_sets_notification_read_and_commits(self):
        user = self._create_user("alice")
        notification = self._create_notification(user.id, "Unread")

        result = self.service.mark_as_read(notification)

        assert result == notification
        assert notification.is_read is True
        assert self.repository.get_by_id(notification.id).is_read is True

    def test_create_notification_does_not_send_email_when_email_notifications_disabled(self):
        user = self._create_user("alice", email_notifications_enabled=False)

        notification = self.service.create_notification(
            user=user,
            notification_type=NotificationType.SYSTEM,
            title="System notification",
            body="This should not send an email.",
        )
        self.session.commit()

        assert notification is not None
        assert self.repository.get_by_id(notification.id) is not None
        assert self.email_gateway.sent_messages == []

    def test_create_notification_persists_notification_even_when_email_delivery_fails(self):
        class FailingEmailGateway:
            def send(self, recipient: str, subject: str, body: str) -> None:
                raise RuntimeError("SMTP unavailable")

        user = self._create_user("alice", email_notifications_enabled=True)

        service = NotificationService(
            self.session,
            self.repository,
            FailingEmailGateway(),
        )

        notification = service.create_notification(
            user=user,
            notification_type=NotificationType.SYSTEM,
            title="System notification",
            body="Email will fail.",
        )
        self.session.commit()

        assert notification is not None
        stored = self.repository.get_by_id(notification.id)
        assert stored is not None
        assert stored.user_id == user.id
        assert stored.title == "System notification"
        assert stored.body == "Email will fail."

    def test_mark_report_message_notifications_as_read_returns_zero_when_no_notifications_exist(self):
        user = self._create_user("alice")
        category = self._create_category()
        report = self._create_report(user.id, category.id)

        updated_count = self.service.mark_report_message_notifications_as_read(
            user.id,
            report.id,
        )

        assert updated_count == 0

    def _create_user(
        self,
        username: str,
        email_notifications_enabled: bool = True,
    ) -> User:
        user = User(
            username=username,
            first_name=username.title(),
            last_name="Example",
            email=f"{username}@example.com",
            password_hash="hashed-password",
            role=Role.CITIZEN,
            is_active=True,
            is_email_verified=True,
            email_notifications_enabled=email_notifications_enabled,
        )
        self.session.add(user)
        self.session.commit()
        return user

    def _create_category(self) -> Category:
        category = Category(name="Roads", is_active=True)
        self.session.add(category)
        self.session.commit()
        return category

    def _create_report(
        self,
        reporter_id: int,
        category_id: int,
        title: str = "Broken light",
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