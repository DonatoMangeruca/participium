import io

import pytest

from participium.core.security import hash_password
from participium.database import remove_session
from participium.models import User
from participium.models.enums import Role
from participium.services.storage_service import StorageService
from tests.e2e.fixtures import application, client, session
from tests.integration.fixtures import TestData

TEST_UPDATE_ME_DATA = TestData(
	{
		"user_account": (
			User,
			{
				"username": "update_me_user",
				"first_name": "Update",
				"last_name": "Me",
				"email": "update@example.com",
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
	}
)


@pytest.mark.e2e
def test_update_me_requires_authentication(session, client):
	TEST_UPDATE_ME_DATA.setup_and_commit(session)

	res = client.put("/api/v1/users/me", json={"first_name": "New"})

	assert res.status_code == 401
	assert res.get_json()["error"] == "Authentication required."


@pytest.mark.e2e
def test_update_me_updates_profile(session, client):
	TEST_UPDATE_ME_DATA.setup_and_commit(session)
	user = TEST_UPDATE_ME_DATA.get_by_id("user_account")
	remove_session()

	with client.session_transaction() as flask_session:
		flask_session["user_id"] = user.id

	res = client.put(
		"/api/v1/users/me",
		json={
			"username": "updated_user_name",
			"first_name": "Updated",
			"last_name": "Name",
			"email_notifications_enabled": False,
		},
	)

	assert res.status_code == 200
	payload = res.get_json()
	assert payload["id"] == user.id
	assert payload["username"] == "updated_user_name"
	assert payload["first_name"] == "Updated"
	assert payload["last_name"] == "Name"
	assert payload["email_notifications_enabled"] is False


@pytest.mark.e2e
def test_update_me_returns_400_for_duplicate_username(session, client):
	TEST_UPDATE_ME_DATA.setup_and_commit(session)
	user = TEST_UPDATE_ME_DATA.get_by_id("user_account")
	remove_session()

	with client.session_transaction() as flask_session:
		flask_session["user_id"] = user.id

	res = client.put(
		"/api/v1/users/me",
		json={"username": "other_user_name"},
	)

	assert res.status_code == 400
	assert res.get_json()["error"] == "Username already in use."


@pytest.mark.e2e
def test_update_me_with_form_data_and_file_upload(session, client, application):
	TEST_UPDATE_ME_DATA.setup_and_commit(session)
	user = TEST_UPDATE_ME_DATA.get_by_id("user_account")
	remove_session()
	application.extensions["container"].storage_service = StorageService()

	with client.session_transaction() as flask_session:
		flask_session["user_id"] = user.id

	data = {
		"first_name": "Form",
		"last_name": "Upload",
		"profile_picture": (io.BytesIO(b"file-bytes"), "avatar.png"),
	}

	res = client.put(
		"/api/v1/users/me",
		data=data,
		content_type="multipart/form-data",
	)

	assert res.status_code == 200
	payload = res.get_json()
	assert payload["first_name"] == "Form"
	assert payload["last_name"] == "Upload"
	assert payload["email_notifications_enabled"] is False
	assert payload["profile_picture_path"]
	assert payload["profile_picture_path"] == "simulated-file"
