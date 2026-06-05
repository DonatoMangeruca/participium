from __future__ import annotations

from datetime import datetime, timedelta

import pytest
from unittest.mock import patch, Mock

from participium.core.exceptions import AuthorizationError, NotFoundError
from participium.models.category import Category
from participium.models.enums import NotificationType, ReportStatus, Role
from participium.models.notification import Notification
from participium.models.report import Report
from participium.models.user import User
from participium.repositories.notification_repository import NotificationRepository
from participium.services.notification_service import NotificationService
from participium.gateways import EmailGateway

from tests.integration.fixtures import TestSession, session, TestData


class TestNotificationService:
    @pytest.fixture
    def notification_repository(self, session):
        return NotificationRepository(session)

    @pytest.fixture
    def email_gateway(self):
        return Mock(spec=EmailGateway)

    @pytest.fixture
    def service(self, session, notification_repository, email_gateway):
        return NotificationService(
            session,
            notification_repository,
            email_gateway
        )
    
    TEST_INPUT_DATA = TestData({
        "category1": (Category, {
            "id": 1,
            "name": "category_name1",
            "is_active": True
        }),
        "category2": (Category, {
            "id": 2,
            "name": "category_name2",
            "is_active": False
        }),
        "user1": (User, {
            "id": 1,
            "username": "username1",
            "email": "user1@mail.com",
            "first_name": "first_name1",
            "last_name": "last_name1",
            "password_hash": "pass_hash1",
            "role": Role.CITIZEN
        }),
        "user2": (User, {
            "id": 2,
            "username": "username2",
            "email": "user2@mail.com",
            "first_name": "first_name2",
            "last_name": "last_name2",
            "password_hash": "pass_hash2",
            "role": Role.CITIZEN,
            "category": "category1",
            "email_notifications_enabled": False
        }),
        "user3": (User, {
            "id": 3,
            "username": "username3",
            "email": "user3@mail.com",
            "first_name": "first_name3",
            "last_name": "last_name3",
            "password_hash": "pass_hash3",
            "role": Role.CITIZEN,
            "email_notifications_enabled": True
        }),
        "report1": (Report, {
            "id": 1,
            "title": "report_title",
            "description": "description",
            "category": "category1",
            "latitude": 10.0,
            "longitude": 10.0,
            "status": ReportStatus.RESOLVED,
            "created_at": datetime.fromisoformat("2000-01-01"),
            "reporter": "user1"
        }),
        "report2": (Report, {
            "id": 2,
            "title": "report_title",
            "description": "description",
            "category": "category2",
            "latitude": 10.0,
            "longitude": 10.0,
            "status": ReportStatus.IN_PROGRESS,
            "created_at": datetime.fromisoformat("2001-01-01"),
            "reporter": "user1"
        }),
        "report3": (Report, {
            "id": 3,
            "title": "report_title",
            "description": "description",
            "category": "category2",
            "latitude": 10.0,
            "longitude": 10.0,
            "status": ReportStatus.REJECTED,
            "created_at": datetime.fromisoformat("2002-01-01"),
            "reporter": "user2"
        }),
        "report4": (Report, {
            "id": 4,
            "title": "report_title",
            "description": "description",
            "category": "category1",
            "latitude": 10.0,
            "longitude": 10.0,
            "status": ReportStatus.PENDING_APPROVAL,
            "created_at": datetime.fromisoformat("2003-01-01"),
            "reporter": "user2"
        }),
        "notification1": (Notification, {
            "id": 1,
            "user": "user1",
            "report": "report1",
            "type": NotificationType.MESSAGE,
            "title": "title",
            "body": "body"
        }),
        "notification2": (Notification, {
            "id": 2,
            "user": "user1",
            "report": "report1",
            "type": NotificationType.STATUS_CHANGE,
            "title": "title",
            "body": "body"
        }),
        "notification3": (Notification, {
            "id": 3,
            "user": "user2",
            "report": "report2",
            "type": NotificationType.MESSAGE,
            "title": "title",
            "body": "body"
        }),
        "notification4": (Notification, {
            "id": 4,
            "user": "user3",
            "report": None,
            "type": NotificationType.MESSAGE,
            "title": "title",
            "body": "body"
        })
    })

    @pytest.mark.parametrize(
        ["user", "notification_type", "title", "body", "report", "expected_notification", "raises_exception"],
        [
            ["user1", NotificationType.SYSTEM, "title", "body", "report1", True, False],
            ["user2", NotificationType.SYSTEM, "title", "body", "report1", True, False],
            ["user3", NotificationType.SYSTEM, "title", "body", "report1", True, True],
            ["user3", NotificationType.SYSTEM, "title", "body", "report1", True, False],
            [None, NotificationType.SYSTEM, "title", "body", "report1", False, False]
        ]
    )
    def test_create_notification(
        self, service, session, email_gateway,
        user, notification_type, title, body, report, expected_notification, raises_exception
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        user = self.TEST_INPUT_DATA.get_by_id(user)
        report = self.TEST_INPUT_DATA.get_by_id(report)

        if raises_exception:
            email_gateway.send.side_effect = Exception

        res = service.create_notification(user, notification_type, title, body, report)

        if expected_notification:
            assert res.title == title
            assert res.body == body
            assert res.user_id == user.id
            assert res.report_id == report.id
            assert res.type == notification_type

            if user and user.email_notifications_enabled:
                email_gateway.send.assert_called_once()
        else:
            assert res is None

    @pytest.mark.parametrize(
        ["recipients", "report", "body", "expected_recipients"],
        [
            [
                ["user1", "user2"],
                "report1",
                "body",
                ["user1", "user2"]
            ],
            [
                ["user1", "user2", "user2", None],
                "report1",
                "body",
                ["user1", "user2"]
            ]
        ]
    )
    def test_notify_status_change(
        self, service, session,
        recipients, report, body, expected_recipients
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        recipients = [self.TEST_INPUT_DATA.get_by_id(recipient) for recipient in recipients]
        expected_recipients = [self.TEST_INPUT_DATA.get_by_id(recipient) for recipient in expected_recipients]

        report = self.TEST_INPUT_DATA.get_by_id(report)
        with patch.object(NotificationService, "create_notification", new=Mock()) as mock:
            service.notify_status_change(
                recipients, report, body
            )
            assert mock.call_count == len(expected_recipients)

    @pytest.mark.parametrize(
        ["recipient", "report", "sender_name", "body"],
        [
            ["user1", "report1", "sender_name", "body"],
            ["user2", "report2", "sender_name", "body"]
        ]
    )
    def test_notify_new_message(
        self, service, session,
        recipient, report, sender_name, body
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        recipient = self.TEST_INPUT_DATA.get_by_id(recipient)
        report = self.TEST_INPUT_DATA.get_by_id(report)

        with patch.object(NotificationService, "create_notification", new=Mock()) as mock:
            service.notify_new_message(recipient, report, sender_name, body)
            mock.assert_called_once()

    @pytest.mark.parametrize(
        ["user_id", "expected_notifications"],
        [
            [1, ["notification1", "notification2"]],
            [2, ["notification3"]]
        ]
    )
    def test_list_notifications(
        self, service, session,
        user_id, expected_notifications
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        expected_notifications = [self.TEST_INPUT_DATA.get_by_id(notification) for notification in expected_notifications]

        res = service.list_notifications(user_id)
        assert len(res) == len(expected_notifications)
        for notification in res:
            assert notification in expected_notifications

    @pytest.mark.parametrize(
        ["user_id", "expected_result"],
        [
            [1, {1: 1}],
            [2, {2: 1}],
            [3, {}]
        ]
    )
    def test_count_unread_message_notifications_by_report(
        self, service, session, user_id, expected_result
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)

        res = service.count_unread_message_notifications_by_report(user_id)

        for k, v in res.items():
            assert k in expected_result.keys()
            assert expected_result[k] == v

    @pytest.mark.parametrize(
        ["user_id", "report_id", "expected_notifications"],
        [
            [1, 1, ["notification1"]],
            [1, 2, []],
            [2, 2, ["notification3"]]
        ]
    )
    def test_mark_report_message_notifications_as_read(
        self, service, session,
        user_id, report_id, expected_notifications
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        expected_notifications = [self.TEST_INPUT_DATA.get_by_id(notification) for notification in expected_notifications]

        res = service.mark_report_message_notifications_as_read(
            user_id, report_id
        )

        assert res == len(expected_notifications)
        for notification in expected_notifications:
            assert notification.is_read

    @pytest.mark.parametrize(
        ["user_id", "notification_id", "expected_notification", "expected_exception"],
        [
            [1, 1, "notification1", None],
            [1, 3, None, AuthorizationError],
            [1, 5, None, NotFoundError]
        ]
    )
    def test_get_user_notification(
        self, service, session,
        user_id, notification_id, expected_notification, expected_exception,
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        expected_notification = self.TEST_INPUT_DATA.get_by_id(expected_notification)

        if expected_exception:
            with pytest.raises(expected_exception):
                service.get_user_notification(user_id, notification_id)
        else:
            res = service.get_user_notification(user_id, notification_id)
            assert res.id == expected_notification.id

    @pytest.mark.parametrize(
        ["notification"],
        [
            ["notification1"],
            ["notification2"],
            ["notification3"]
        ]
    )
    def test_mark_as_read(
        self, service, session,
        notification
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        notification = self.TEST_INPUT_DATA.get_by_id(notification)

        res = service.mark_as_read(notification)

        assert res.is_read