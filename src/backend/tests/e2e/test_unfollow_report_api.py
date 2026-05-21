import pytest

from participium.core.security import hash_password
from participium.database import remove_session
from participium.models import Category, Report, ReportFollower, User
from participium.models.enums import ReportStatus, Role
from tests.e2e.fixtures import application, client, session
from tests.integration.fixtures import TestData

TEST_UNFOLLOW_REPORT_DATA = TestData(
	{
		"category": (
			Category,
			{
				"name": "Roads",
				"is_active": True,
			},
		),
		"user_account": (
			User,
			{
				"username": "unfollow_user",
				"first_name": "Unfollow",
				"last_name": "User",
				"email": "unfollow@example.com",
				"password_hash": hash_password("password123"),
				"role": Role.CITIZEN,
				"is_active": True,
				"is_email_verified": True,
				"email_notifications_enabled": True,
			},
		),
		"operator_account": (
			User,
			{
				"username": "operator_user",
				"first_name": "Operator",
				"last_name": "User",
				"email": "operator@example.com",
				"password_hash": hash_password("password123"),
				"role": Role.OPERATOR,
				"is_active": True,
				"is_email_verified": True,
				"email_notifications_enabled": True,
			},
		),
		"report_item": (
			Report,
			{
				"title": "Broken light",
				"description": "Street light not working",
				"latitude": 45.0,
				"longitude": 9.0,
				"is_anonymous": False,
				"status": ReportStatus.ASSIGNED,
				"reporter": "user_account",
				"category": "category",
			},
		),
		"report_follower": (
			ReportFollower,
			{
				"report": "report_item",
				"user": "user_account",
			},
		),
	}
)


@pytest.mark.e2e
def test_unfollow_report_api_requires_authentication(session, client):
	TEST_UNFOLLOW_REPORT_DATA.setup_and_commit(session)
	report = TEST_UNFOLLOW_REPORT_DATA.get_by_id("report_item")

	res = client.delete(f"/api/v1/reports/{report.id}/follow")

	assert res.status_code == 401
	assert res.get_json()["error"] == "Authentication required."


@pytest.mark.e2e
def test_unfollow_report_api_requires_citizen_role(session, client):
	TEST_UNFOLLOW_REPORT_DATA.setup_and_commit(session)
	report = TEST_UNFOLLOW_REPORT_DATA.get_by_id("report_item")
	operator = TEST_UNFOLLOW_REPORT_DATA.get_by_id("operator_account")
	remove_session()

	with client.session_transaction() as flask_session:
		flask_session["user_id"] = operator.id

	res = client.delete(f"/api/v1/reports/{report.id}/follow")

	assert res.status_code == 403
	assert res.get_json()["error"] == "You do not have permission to perform this action."


@pytest.mark.e2e
def test_unfollow_report_api_removes_follower(session, client):
	TEST_UNFOLLOW_REPORT_DATA.setup_and_commit(session)
	report = TEST_UNFOLLOW_REPORT_DATA.get_by_id("report_item")
	user = TEST_UNFOLLOW_REPORT_DATA.get_by_id("user_account")
	report_id = report.id
	user_id = user.id
	remove_session()

	with client.session_transaction() as flask_session:
		flask_session["user_id"] = user.id

	res = client.delete(f"/api/v1/reports/{report_id}/follow")

	assert res.status_code == 200
	delete_payload = res.get_json()
	assert delete_payload["id"] == report_id
	remove_session()
	session.expire_all()
	deleted_follower = session.query(ReportFollower).filter_by(
		report_id=report_id,
		user_id=user_id,
	).first()
	assert deleted_follower is None

	detail_res = client.get(f"/api/v1/reports/{report_id}")

	assert detail_res.status_code == 200
	payload = detail_res.get_json()
	assert payload["id"] == report_id
	assert payload["is_followed_by_current_user"] is False
	assert payload["followers_count"] == 0
