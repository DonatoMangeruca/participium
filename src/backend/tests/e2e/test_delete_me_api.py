import pytest

from participium.core.security import hash_password
from participium.database import remove_session
from participium.models import User
from participium.models.enums import Role
from tests.e2e.fixtures import application, client, session
from tests.integration.fixtures import TestData

TEST_DELETE_ME_DATA = TestData(
	{
		"user_account": (
			User,
			{
				"username": "delete_me_user",
				"first_name": "Delete",
				"last_name": "Me",
				"email": "delete@example.com",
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
def test_delete_me_requires_authentication(session, client):
	TEST_DELETE_ME_DATA.setup_and_commit(session)

	res = client.delete("/api/v1/users/me")

	assert res.status_code == 401
	assert res.get_json()["error"] == "Authentication required."


@pytest.mark.e2e
def test_delete_me_deletes_account(session, client):
	TEST_DELETE_ME_DATA.setup_and_commit(session)
	user = TEST_DELETE_ME_DATA.get_by_id("user_account")
	user_id = user.id
	remove_session()

	with client.session_transaction() as flask_session:
		flask_session["user_id"] = user.id

	res = client.delete("/api/v1/users/me")

	assert res.status_code == 200
	assert res.get_json()["message"] == "Account deleted."

	me_res = client.get("/api/v1/users/me")
	assert me_res.status_code == 401

	session.expire_all()
	deleted_user = session.query(User).filter_by(id=user_id).first()
	assert deleted_user is None
