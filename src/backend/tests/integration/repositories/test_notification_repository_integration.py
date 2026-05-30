from __future__ import annotations

from datetime import datetime, timedelta

import pytest

from sqlalchemy import select
from participium.models.category import Category
from participium.models.enums import NotificationType, ReportStatus, Role
from participium.models.notification import Notification
from participium.models.report import Report
from participium.models.user import User
from participium.repositories.notification_repository import NotificationRepository
from tests.integration.fixtures import session, TestData


@pytest.mark.integration
class TestNotificationRepository:

    @pytest.fixture()
    def repository(self, session):
        return NotificationRepository(session)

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
            "password_hash": "pass_hash1"
        }),
        "user2": (User, {
            "id": 2,
            "username": "username2",
            "email": "user2@mail.com",
            "first_name": "first_name2",
            "last_name": "last_name2",
            "password_hash": "pass_hash2"
        }),
        "user3": (User, {
            "id": 3,
            "username": "username3",
            "email": "user3@mail.com",
            "first_name": "first_name3",
            "last_name": "last_name3",
            "password_hash": "pass_hash3"
        }),
        "report1": (Report, {
            "id": 1,
            "title": "report_title",
            "description": "description",
            "category": "category1",
            "latitude": 10.0,
            "longitude": 10.0,
        }),
        "report2": (Report, {
            "id": 2,
            "title": "report_title",
            "description": "description",
            "category": "category2",
            "latitude": 10.0,
            "longitude": 10.0,
        }),
        "report3": (Report, {
            "id": 3,
            "title": "report_title",
            "description": "description",
            "category": "category2",
            "latitude": 10.0,
            "longitude": 10.0,
        }),
        "notification1": (Notification, {
            "id": 1,
            "user": "user1",
            "report": "report1",
            "type": NotificationType.SYSTEM,
            "title": "title1",
            "body": "body1",
            "is_read": False
        }),
        "notification2": (Notification, {
            "id": 2,
            "user": "user1",
            "report": "report1",
            "type": NotificationType.SYSTEM,
            "title": "title2",
            "body": "body2",
            "is_read": True
        }),
        "notification3": (Notification, {
            "id": 3,
            "user": "user2",
            "report": "report2",
            "type": NotificationType.SYSTEM,
            "title": "title3",
            "body": "body3",
            "is_read": False
        }),
        "notification4": (Notification, {
            "id": 4,
            "user": "user3",
            "report": "report3",
            "type": NotificationType.SYSTEM,
            "title": "title4",
            "body": "body4",
            "is_read": True
        }),
        "notification5": (Notification, {
            "id": 5,
            "user": "user1",
            "report": "report1",
            "type": NotificationType.MESSAGE,
            "title": "title5",
            "body": "body5",
            "is_read": False
        }),
        "notification6": (Notification, {
            "id": 6,
            "user": "user1",
            "report": "report2",
            "type": NotificationType.MESSAGE,
            "title": "title6",
            "body": "body6",
            "is_read": False
        }),
    })

    @pytest.mark.parametrize(
        ["notification"],
        [
            [Notification(
                user_id= 1,
                title="title",
                body="body",
                type=NotificationType.SYSTEM
            )]
        ]
    )
    def test_add(self, session, repository, notification):
        repository.add(notification)
        session.commit()

        added = session.get(Notification, notification.id)

        assert added is not None
        assert added.id == notification.id
        assert added.user_id == notification.user_id
        assert added.type == notification.type
        assert added.body == notification.body
        assert added.is_read == notification.is_read

    @pytest.mark.parametrize(
        ["user", "expected_notifications"],
        [
            ["user1", ["notification1", "notification2", "notification5", "notification6"]],
            ["user2", ["notification3"]]
        ]
    )    
    def test_list_for_user(self, session, repository, user, expected_notifications):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        user = self.TEST_INPUT_DATA.get_by_id(user)

        notifications = [self.TEST_INPUT_DATA.get_by_id(notification) for notification in expected_notifications]
        res = repository.list_for_user(user.id)
        assert len(notifications) == len(res)
        for notification in res:
            assert notification in notifications
    
    @pytest.mark.parametrize(
        ["user", "report", "expected_notifications"],
        [
            ["user1", "report1", ["notification5"]],
            ["user1", None, ["notification5", "notification6"]]
        ]
    )
    def test_list_unread_message_notifications(
        self, session, repository,
        user, report, expected_notifications
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        notifications = [self.TEST_INPUT_DATA.get_by_id(notification) for notification in expected_notifications]
        user = self.TEST_INPUT_DATA.get_by_id(user)
        report = self.TEST_INPUT_DATA.get_by_id(report)

        res = repository.list_unread_message_notifications(
            user_id=user.id if user else None,
            report_id=report.id if report else None
        )

        assert len(res) == len(notifications)
        for notification in res:
            assert notification in notifications
    
    @pytest.mark.parametrize(
        ["user", "expected_notifications"],
        [
            ["user1", ["notification3", "notification4"]],
            ["user2", ["notification1", "notification2", "notification4", "notification5", "notification6"]]
        ]
    )
    def test_delete_for_user(
        self, session, repository,
        user, expected_notifications
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        user = self.TEST_INPUT_DATA.get_by_id(user)
        notifications = [self.TEST_INPUT_DATA.get_by_id(notification) for notification in expected_notifications]

        repository.delete_for_user(user.id)
        session.commit()

        remained_notifications = list(session.scalars(select(Notification)))

        assert len(remained_notifications) == len(notifications)

        for notification in remained_notifications:
            assert notification in notifications 