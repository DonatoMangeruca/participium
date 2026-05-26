import pytest

from participium.core.security import hash_password
from participium.database import remove_session
from participium.models import Category, Report, User
from participium.models.enums import ReportStatus, Role
from tests.e2e.fixtures import application, client, session
from tests.integration.fixtures import TestData

TEST_MY_REPORTS_DATA = TestData(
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
				"username": "reports_user",
				"first_name": "Report",
				"last_name": "Owner",
				"email": "reports@example.com",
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
		"report_one": (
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
		"report_two": (
			Report,
			{
				"title": "Pothole",
				"description": "Large pothole",
				"latitude": 45.1,
				"longitude": 9.1,
				"is_anonymous": False,
				"status": ReportStatus.ASSIGNED,
				"reporter": "user_account",
				"category": "category",
			},
		),
		"other_report": (
			Report,
			{
				"title": "Graffiti",
				"description": "Wall graffiti",
				"latitude": 45.2,
				"longitude": 9.2,
				"is_anonymous": False,
				"status": ReportStatus.ASSIGNED,
				"reporter": "secondary_user",
				"category": "category",
			},
		),
	}
)


@pytest.mark.e2e
def test_my_reports_requires_authentication(session, client):
	TEST_MY_REPORTS_DATA.setup_and_commit(session)

	res = client.get("/api/v1/users/me/reports")

	assert res.status_code == 401
	assert res.get_json()["error"] == "Authentication required."


@pytest.mark.e2e
def test_my_reports_returns_only_current_user_reports(session, client):
	TEST_MY_REPORTS_DATA.setup_and_commit(session)
	user = TEST_MY_REPORTS_DATA.get_by_id("user_account")
	report_one = TEST_MY_REPORTS_DATA.get_by_id("report_one")
	report_two = TEST_MY_REPORTS_DATA.get_by_id("report_two")
	remove_session()

	with client.session_transaction() as flask_session:
		flask_session["user_id"] = user.id

	res = client.get("/api/v1/users/me/reports")

	assert res.status_code == 200
	payload = res.get_json()
	report_ids = {item["id"] for item in payload}
	expected_ids = {report_one.id, report_two.id}

	assert report_ids == expected_ids
