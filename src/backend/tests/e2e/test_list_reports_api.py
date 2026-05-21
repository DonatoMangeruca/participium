import pytest

from participium.core.security import hash_password
from participium.database import remove_session
from participium.models import Category, Report, User
from participium.models.enums import ReportStatus, Role
from tests.e2e.fixtures import application, client, session
from tests.integration.fixtures import TestData


TEST_LIST_REPORTS_DATA = TestData(
    {
        "citizen1": (
            User,
            {
                "id": 1,
                "username": "report_user",
                "first_name": "Report",
                "last_name": "User",
                "email": "report@example.com",
                "password_hash": hash_password("password123"),
                "role": Role.CITIZEN,
                "is_active": True,
                "is_email_verified": True,
                "email_notifications_enabled": True,
            },
        ),
        "category1": (
            Category,
            {
                "id": 1,
                "name": "Roads",
                "is_active": True,
            },
        ),
        "report1": (
            Report,
            {
                "id": 1,
                "title": "Broken streetlight",
                "description": "The streetlight is broken.",
                "latitude": 45.0,
                "longitude": 7.0,
                "status": ReportStatus.IN_PROGRESS,
                "is_anonymous": False,
                "reporter_id": 1,
                "category_id": 1,
            },
        ),
    }
)


@pytest.mark.parametrize(
    [
        "input_data",
        "user",
        "query_string",
        "expected_status_code",
    ],
    [
        [TEST_LIST_REPORTS_DATA, None, {}, 200],
        [TEST_LIST_REPORTS_DATA, "citizen1", {}, 200],
        [
            TEST_LIST_REPORTS_DATA,
            None,
            {"status": "INVALID_STATUS"},
            400,
        ],
    ],
)
@pytest.mark.e2e
def test_list_reports_api(
    session,
    client,
    input_data,
    user,
    query_string,
    expected_status_code,
):
    input_data.setup_and_commit(session)

    logged_user = input_data.get_by_id(user)

    remove_session()

    with client.session_transaction() as flask_session:
        flask_session["user_id"] = logged_user.id if logged_user else None

    res = client.get(
        "/api/v1/reports",
        query_string=query_string,
    )

    assert res.status_code == expected_status_code

    if expected_status_code == 200:
        payload = res.get_json()

        assert isinstance(payload, list)
        assert len(payload) == 1

        assert payload[0]["id"] == 1
        assert payload[0]["title"] == "Broken streetlight"

        if "category" in payload[0]:
            assert payload[0]["category"]["id"] == 1

    if expected_status_code == 400:
        assert "error" in res.get_json()