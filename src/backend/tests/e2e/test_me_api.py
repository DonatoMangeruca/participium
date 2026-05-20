import pytest

from participium.core.security import hash_password
from participium.database import remove_session
from participium.models import User
from participium.models.enums import Role
from tests.e2e.fixtures import application, client, session
from tests.integration.fixtures import TestData

TEST_ME_DATA = TestData(
	{
		"user_account": (
			User,
			{
				"username": "me_user",
				"first_name": "Me",
				"last_name": "User",
				"email": "me@example.com",
				"password_hash": hash_password("password123"),
				"role": Role.CITIZEN,
				"is_active": True,
				"is_email_verified": True,
				"email_notifications_enabled": True,
			},
		)
	}
)


@pytest.mark.e2e
def test_me_api_requires_authentication(session, client):
	TEST_ME_DATA.setup_and_commit(session)

	res = client.get("/api/v1/users/me")

	assert res.status_code == 401
	assert res.get_json()["error"] == "Authentication required."


@pytest.mark.e2e
def test_me_api_returns_current_user(session, client):
	TEST_ME_DATA.setup_and_commit(session)
	user = TEST_ME_DATA.get_by_id("user_account")
	remove_session()

	with client.session_transaction() as flask_session:
		flask_session["user_id"] = user.id

	res = client.get("/api/v1/users/me")

	assert res.status_code == 200
	payload = res.get_json()
	assert payload["id"] == user.id
	assert payload["username"] == user.username
	assert payload["email"] == user.email
