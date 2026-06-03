import pytest
from unittest.mock import Mock

from tests.unit.fixtures import session_mock
from participium.models.enums import NotificationType, Role
from participium.models import User, Report, Notification
from participium.services.notification_service import NotificationService
from participium.core.exceptions import NotFoundError, AuthorizationError

@pytest.mark.unit
class TestNotificationService:
    @pytest.fixture
    def notification_repository(self):
        return Mock()

    @pytest.fixture
    def email_gateway(self):
        return Mock()

    @pytest.fixture
    def service(self, session_mock, notification_repository, email_gateway):
        return NotificationService(session_mock, notification_repository, email_gateway)

    USER1 = User(
        id=1,
        username="rebecca",
        first_name="Rebecca",
        last_name="Laurenti",
        email="rebecca@test.com",
        password_hash="hashed-password",
        role=Role.CITIZEN,
        category_id=None,
        is_active=True,
        is_email_verified=False,
        email_notifications_enabled=True,
        profile_picture_path=None,
    )
    USER2 = User(
        id=2,
        username="rebecca",
        first_name="Rebecca",
        last_name="Laurenti",
        email="rebecca@test.com",
        password_hash="hashed-password",
        role=Role.CITIZEN,
        category_id=None,
        is_active=True,
        is_email_verified=False,
        email_notifications_enabled=False,
        profile_picture_path=None,
    )

    REPORT1 = Report(
        id=1,
        reporter_id=2,
        reporter=USER1,
        category_id=10,
        status_history=[]
    )

    @pytest.mark.parametrize(
        ["user", "notification_type", "title", "body", "report", "expected_result", "raises_email_exception"],
        [
            [None, NotificationType.SYSTEM, "title", "body", None, False, False],
            [USER1, NotificationType.STATUS_CHANGE, "title", "body", REPORT1, True, False],
            [USER1, NotificationType.SYSTEM, "title", "body", None, True, False],
            [USER1, NotificationType.STATUS_CHANGE, "title", "body", REPORT1, True, True],
            [USER2, NotificationType.SYSTEM, "title","body",None,True,False,]
        ]
    )
    def test_create_notification(
        self, service, notification_repository, email_gateway,
        user, notification_type, title, body, report, expected_result, raises_email_exception
    ):
        if raises_email_exception:
            email_gateway.send.side_effect = Exception()
            
        res = service.create_notification(
            user=user,
            notification_type=notification_type,
            title=title,
            body=body,
            report=report
        )
        if not expected_result:
            notification_repository.add.assert_not_called()
            assert res is None
        else:
            notification_repository.add.assert_called_once()
            assert res.user_id == user.id
            assert res.report_id == report.id if report else res.report_id == None
            assert res.type == notification_type
            assert res.title == title
            assert res.body == body
            assert res.is_read is False

    @pytest.mark.parametrize(
        ["recipients", "report", "body", "expected_notifications", "expected_recipients"],
        [
            [
                [USER1, USER1, None, USER2],
                REPORT1,
                "notification_body",
                2,
                [USER1, USER2]
            ]
        ]
    )
    def test_notify_status_change(
        self, service, recipients, report, body, expected_notifications, expected_recipients
    ):
        service.create_notification = Mock()

        service.notify_status_change(recipients, report, body)

        assert service.create_notification.call_count == expected_notifications
        for rec in expected_recipients:
            service.create_notification.assert_any_call(
                rec, NotificationType.STATUS_CHANGE,
                f"Report #{report.id} status updated", body,
                report=report
            )

    @pytest.mark.parametrize(
        ["recipient", "report", "sender_name", "body"],
        [
            [USER1, REPORT1, "sender_name", "notification_body"]
        ]
    )
    def test_notify_new_message(
        self, service,
        recipient, report, sender_name, body
    ):
        service.create_notification = Mock()
        service.notify_new_message(
            recipient, report, sender_name, body
        )

        service.create_notification.assert_called_once_with(
            recipient,
            NotificationType.MESSAGE,
            f"New message on report #{report.id}",
            f"{sender_name}: {body}",
            report=report
        )
    
    @pytest.mark.parametrize(
        ["notifications", "user"],
        [
            [
                [Notification(
                    id=1,
                    user_id=1,
                    type=NotificationType.STATUS_CHANGE,
                    title="title",
                    body="body"
                )],
                USER1
            ]
        ]
    )
    def test_list_notifications(
        self, service, notification_repository,
        notifications, user
    ):
        notification_repository.list_for_user.return_value = notifications

        res = service.list_notifications(user.id)

        notification_repository.list_for_user.assert_called_once_with(user.id)

        assert res == notifications

    @pytest.mark.parametrize(
        ["notifications", "user_id", "expected_result"],
        [
            [
                [
                    Notification(
                        id=1,
                        user_id=1,
                        report_id=1,
                        type=NotificationType.STATUS_CHANGE,
                        title="title",
                        body="body"
                    ),
                    Notification(
                        id=1,
                        user_id=1,
                        report_id=1,
                        type=NotificationType.STATUS_CHANGE,
                        title="title",
                        body="body"
                    ),
                    Notification(
                        id=1,
                        user_id=1,
                        report_id=2,
                        type=NotificationType.STATUS_CHANGE,
                        title="title",
                        body="body"
                    ),
                    Notification(
                        id=1,
                        user_id=1,
                        report_id=3,
                        type=NotificationType.STATUS_CHANGE,
                        title="title",
                        body="body"
                    )
                ],
                1,
                {
                    1: 2,
                    2: 1,
                    3: 1
                }
            ]
        ]
    )
    def test_count_unread_message_notifications_by_report(
        self, service, notification_repository,
        notifications, user_id, expected_result
    ):
        notification_repository.list_unread_message_notifications.return_value = notifications

        res = service.count_unread_message_notifications_by_report(user_id)

        notification_repository.list_unread_message_notifications.assert_called_once_with(user_id=user_id)

        assert res == expected_result

    @pytest.mark.parametrize(
        ["notifications", "user_id", "report_id", "expected_result"],
        [
            [
                [
                    Notification(
                        id=1,
                        user_id=1,
                        report_id=1,
                        type=NotificationType.STATUS_CHANGE,
                        title="title",
                        body="body"
                    ),
                    Notification(
                        id=2,
                        user_id=1,
                        report_id=1,
                        type=NotificationType.STATUS_CHANGE,
                        title="title",
                        body="body"
                    )
                ],
                1,
                1,
                2
            ]
        ]
    )
    def test_mark_report_message_notifications_as_read(
        self, session_mock, service, notification_repository,
        notifications, user_id, report_id, expected_result
    ):
        notification_repository.list_unread_message_notifications.return_value = notifications

        res = service.mark_report_message_notifications_as_read(user_id, report_id)

        if expected_result > 0:
            session_mock.commit.assert_called_once()
        else:
            session_mock.commit.assert_not_called()

        assert res == expected_result
        assert all(notification.is_read for notification in notifications)

    @pytest.mark.parametrize(
        ["notification", "user_id", "notification_id", "expected_exception"],
        [
            [
                Notification(
                    id=1,
                    user_id=1,
                    report_id=1,
                    type=NotificationType.STATUS_CHANGE,
                    title="title",
                    body="body"
                ),
                1,
                1,
                None
            ],
            [
                None,
                1,
                1,
                NotFoundError
            ],
            [
                Notification(
                    id=1,
                    user_id=2,
                    report_id=1,
                    type=NotificationType.STATUS_CHANGE,
                    title="title",
                    body="body"
                ),
                1,
                1,
                AuthorizationError
            ],
        ]
    )
    def test_get_user_notification(
        self, service, notification_repository,
        notification, user_id, notification_id, expected_exception
    ):
        notification_repository.get_by_id.return_value = notification
        if expected_exception:
            with pytest.raises(expected_exception):
                service.get_user_notification(user_id, notification_id)
        else:
            result = service.get_user_notification(user_id, notification_id)
            notification_repository.get_by_id.assert_called_once_with(notification_id)
            assert result == notification
    
    @pytest.mark.parametrize(
        ["notification"],
        [
            [
                Notification(
                    id=1,
                    user_id=1,
                    report_id=1,
                    type=NotificationType.STATUS_CHANGE,
                    title="title",
                    body="body"
                ),
            ]
        ]
    )
    def test_mark_as_read(
        self, session_mock, service, notification
    ):
        result = service.mark_as_read(notification)

        assert result == notification
        assert notification.is_read is True
        session_mock.commit.assert_called_once_with()