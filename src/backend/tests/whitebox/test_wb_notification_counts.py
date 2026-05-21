from __future__ import annotations

import pytest
from unittest.mock import Mock

from participium.services.notification_service import NotificationService
from participium.repositories.notification_repository import NotificationRepository
from participium.models.notification import Notification

pytestmark = pytest.mark.whitebox


# Structural tests for NotificationService.count_unread_message_notifications_by_report
# belong here. The current runnable smoke check is kept in test_wb_task06_smoke.py.

@pytest.fixture
def notification_repository_mock():
     return Mock(spec = NotificationRepository)

@pytest.fixture
def notification_service(notification_repository_mock):
     return NotificationService(notification_repository = notification_repository_mock)


def test_empty_list(notification_service, notification_repository_mock):
     notification_repository_mock.list_unread_message_notifications.return_value = []
     result = notification_service.count_unread_message_notifications_by_report(user_id = 1)

     assert result == {}

def test_not_empty_list_report_id_none(notification_service, notification_repository_mock):
     notification_repository_mock.list_unread_message_notifications.return_value = [
          Notification(report_id = None)
     ]     

     result = notification_service.count_unread_message_notifications_by_report(user_id = 1)
     assert result == {}

def test_not_empty_list_report_id_not_none(notification_service, notification_repository_mock):
     notification_repository_mock.list_unread_message_notifications.return_value = [
          Notification(report_id = 1)
     ]
     result = notification_service.count_unread_message_notifications_by_report(user_id = 1)
     assert result == {1:1}

def test_counts_two_reports(notification_service, notification_repository_mock):
     notification_repository_mock.list_unread_message_notifications.return_value = [
          Notification(report_id = 1),
          Notification(report_id = None),
     ]

     result = notification_service.count_unread_message_notifications_by_report(user_id = 1)
     assert result == {1:1}

def test_counts_multiple_reports(notification_service, notification_repository_mock):
     notification_repository_mock.list_unread_message_notifications.return_value = [
          Notification(report_id = 1),
          Notification(report_id = None),
          Notification(report_id = 1),
          Notification(report_id = 1),
          Notification(report_id = 2),
          Notification(report_id = 3),
     ]

     result = notification_service.count_unread_message_notifications_by_report(user_id = 1)
     assert result == {1: 3, 2: 1, 3: 1}


