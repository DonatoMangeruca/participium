import pytest

from participium.core.security import hash_password
from participium.database import remove_session
from participium.models import Category, Report, User
from participium.models.enums import ReportStatus, Role
from tests.e2e.fixtures import application, client, session
from tests.integration.fixtures import TestData

TEST_FOLLOW_REPORT_DATA = TestData(
    {
        "category": (
            Category,
            {
                "name": "Roads",
                "is_active": True,
            },
        ),
        "citizen_user": (
            User,
            {
                "username": "citizen_1",
                "first_name": "Citizen",
                "last_name": "One",
                "email": "citizen1@example.com",
                "password_hash": hash_password("password123"),
                "role": Role.CITIZEN,
                "is_active": True,
                "is_email_verified": True,
                "email_notifications_enabled": True,
            },
        ),
        "operator_user": (
            User,
            {
                "username": "operator_1",
                "first_name": "Operator",
                "last_name": "One",
                "email": "operator1@example.com",
                "password_hash": hash_password("password123"),
                "role": Role.OPERATOR,
                "is_active": True,
                "is_email_verified": True,
                "email_notifications_enabled": True,
            },
        ),
        "report": (
            Report,
            {
                "title": "Broken light",
                "description": "Street light not working",
                "latitude": 45.0,
                "longitude": 9.0,
                "is_anonymous": False,
                "status": ReportStatus.ASSIGNED,
                "reporter": "citizen_user",
                "category": "category",
            },
        ),
    }
)


@pytest.mark.e2e
def test_follow_report_api_requires_authentication(session, client):
    TEST_FOLLOW_REPORT_DATA.setup_and_commit(session)
    report = TEST_FOLLOW_REPORT_DATA.get_by_id("report")

    res = client.post(f"/api/v1/reports/{report.id}/follow")

    assert res.status_code == 401
    assert res.get_json()["error"] == "Authentication required."


@pytest.mark.e2e
def test_follow_report_api_requires_citizen_role(session, client):
    TEST_FOLLOW_REPORT_DATA.setup_and_commit(session)
    report = TEST_FOLLOW_REPORT_DATA.get_by_id("report")
    operator = TEST_FOLLOW_REPORT_DATA.get_by_id("operator_user")
    remove_session()

    with client.session_transaction() as flask_session:
        flask_session["user_id"] = operator.id

    res = client.post(f"/api/v1/reports/{report.id}/follow")

    assert res.status_code == 403
    assert res.get_json()["error"] == "You do not have permission to perform this action."


@pytest.mark.e2e
def test_follow_report_api_creates_follower(session, client):
    TEST_FOLLOW_REPORT_DATA.setup_and_commit(session)
    report = TEST_FOLLOW_REPORT_DATA.get_by_id("report")
    user = TEST_FOLLOW_REPORT_DATA.get_by_id("citizen_user")
    report_id = report.id
    user_id = user.id
    remove_session()

    with client.session_transaction() as flask_session:
        flask_session["user_id"] = user_id

    res = client.post(f"/api/v1/reports/{report_id}/follow")

    assert res.status_code == 200

    detail_res = client.get(f"/api/v1/reports/{report_id}")

    assert detail_res.status_code == 200
    payload = detail_res.get_json()
    assert payload["id"] == report_id
    assert payload["is_followed_by_current_user"] is True
    assert payload["followers_count"] == 1
