import pytest

from participium.core.security import hash_password
from participium.database import remove_session
from participium.models import Notification, User
from participium.models.enums import NotificationType, Role
from tests.e2e.fixtures import application, client, session
from tests.integration.fixtures import TestData

TEST_MY_NOTIFICATIONS_DATA = TestData(
	{
		"user_account": (
			User,
			{
				"username": "notifications_user",
				"first_name": "Notify",
				"last_name": "User",
				"email": "notify@example.com",
				"password_hash": hash_password("password123"),
				"role": Role.CITIZEN,
				"is_active": True,
				"is_email_verified": True,
				"email_notifications_enabled": True,
			},
		),
		"secondary_user": (
			User,
			{
				"username": "other_user_name",
				"first_name": "Other",
				"last_name": "User",
				"email": "other@example.com",
				"password_hash": hash_password("password123"),
				"role": Role.CITIZEN,
				"is_active": True,
				"is_email_verified": True,
				"email_notifications_enabled": True,
			},
		),
		"notification_one": (
			Notification,
			{
				"user": "user_account",
				"report_id": None,
				"type": NotificationType.SYSTEM,
				"title": "System update",
				"body": "First notification",
				"is_read": False,
			},
		),
		"notification_two": (
			Notification,
			{
				"user": "user_account",
				"report_id": None,
				"type": NotificationType.MESSAGE,
				"title": "New message",
				"body": "Second notification",
				"is_read": True,
			},
		),
		"other_notification": (
			Notification,
			{
				"user": "secondary_user",
				"report_id": None,
				"type": NotificationType.SYSTEM,
				"title": "Other user",
				"body": "Other notification",
				"is_read": False,
			},
		),
	}
)


@pytest.mark.e2e
def test_my_notifications_requires_authentication(session, client):
	TEST_MY_NOTIFICATIONS_DATA.setup_and_commit(session)

	res = client.get("/api/v1/users/me/notifications")

	assert res.status_code == 401
	assert res.get_json()["error"] == "Authentication required."


@pytest.mark.e2e
def test_my_notifications_returns_only_current_user_notifications(session, client):
	TEST_MY_NOTIFICATIONS_DATA.setup_and_commit(session)
	user = TEST_MY_NOTIFICATIONS_DATA.get_by_id("user_account")
	notification_one = TEST_MY_NOTIFICATIONS_DATA.get_by_id("notification_one")
	notification_two = TEST_MY_NOTIFICATIONS_DATA.get_by_id("notification_two")
	remove_session()

	with client.session_transaction() as flask_session:
		flask_session["user_id"] = user.id

	res = client.get("/api/v1/users/me/notifications")

	assert res.status_code == 200
	payload = res.get_json()
	notification_ids = {item["id"] for item in payload}
	expected_ids = {notification_one.id, notification_two.id}

	assert notification_ids == expected_ids
