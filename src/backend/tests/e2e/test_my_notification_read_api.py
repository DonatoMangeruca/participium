import pytest

from participium.core.security import hash_password
from participium.database import remove_session
from participium.models import Notification, User
from participium.models.enums import NotificationType, Role
from tests.e2e.fixtures import application, client, session
from tests.integration.fixtures import TestData

TEST_NOTIFICATION_READ_DATA = TestData(
	{
		"user_account": (
			User,
			{
			"username": "notification_user",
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
		"notification": (
			Notification,
			{
			"user": "user_account",
				"report_id": None,
				"type": NotificationType.SYSTEM,
				"title": "System update",
				"body": "Notification for testing",
				"is_read": False,
			},
		),
	}
)


@pytest.mark.e2e
def test_mark_notification_read_requires_authentication(session, client):
	TEST_NOTIFICATION_READ_DATA.setup_and_commit(session)
	notification = TEST_NOTIFICATION_READ_DATA.get_by_id("notification")

	res = client.post(f"/api/v1/users/me/notifications/{notification.id}/read")

	assert res.status_code == 401
	assert res.get_json()["error"] == "Authentication required."


@pytest.mark.e2e
def test_mark_notification_read_returns_404_for_missing_notification(session, client):
	TEST_NOTIFICATION_READ_DATA.setup_and_commit(session)
	user = TEST_NOTIFICATION_READ_DATA.get_by_id("user_account")
	remove_session()

	with client.session_transaction() as flask_session:
		flask_session["user_id"] = user.id

	res = client.post("/api/v1/users/me/notifications/9999/read")

	assert res.status_code == 404
	assert res.get_json()["error"] == "Notification not found."


@pytest.mark.e2e
def test_mark_notification_read_marks_as_read(session, client):
	TEST_NOTIFICATION_READ_DATA.setup_and_commit(session)
	user = TEST_NOTIFICATION_READ_DATA.get_by_id("user_account")
	notification = TEST_NOTIFICATION_READ_DATA.get_by_id("notification")
	remove_session()

	with client.session_transaction() as flask_session:
		flask_session["user_id"] = user.id

	res = client.post(f"/api/v1/users/me/notifications/{notification.id}/read")

	assert res.status_code == 200
	payload = res.get_json()
	assert payload["id"] == notification.id
	assert payload["type"] == NotificationType.SYSTEM.value
	assert payload["is_read"] is True
