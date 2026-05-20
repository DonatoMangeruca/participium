import pytest

from participium.core.security import hash_password
from participium.database import remove_session
from participium.models import Category, Message, Report, User
from participium.models.enums import ReportStatus, Role
from tests.e2e.fixtures import application, client, session
from tests.integration.fixtures import TestData


TEST_LIST_MESSAGES_DATA = TestData(
    {
        "citizen1": (
            User,
            {
                "id": 1,
                "username": "message_user",
                "first_name": "Message",
                "last_name": "User",
                "email": "message@example.com",
                "password_hash": hash_password("password123"),
                "role": Role.CITIZEN,
                "is_active": True,
                "is_email_verified": True,
                "email_notifications_enabled": True,
            },
        ),
        "other_user": (
            User,
            {
                "id": 2,
                "username": "other_message_user",
                "first_name": "Other",
                "last_name": "User",
                "email": "other.message@example.com",
                "password_hash": hash_password("password123"),
                "role": Role.CITIZEN,
                "is_active": True,
                "is_email_verified": True,
                "email_notifications_enabled": True,
            },
        ),
        "category": (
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
                "status": ReportStatus.PENDING_APPROVAL,
                "is_anonymous": False,
                "reporter_id": 1,
                "category_id": 1,
            },
        ),
        "message1": (
            Message,
            {
                "id": 1,
                "report_id": 1,
                "sender_id": 1,
                "recipient_id": None,
                "body": "Hello, this is a test message.",
            },
        ),
    }
)


@pytest.mark.parametrize(
    ["input_data", "user", "report_id", "expected_status_code"],
    [
        [TEST_LIST_MESSAGES_DATA, None, 1, 401],
        [TEST_LIST_MESSAGES_DATA, "citizen1", 1, 200],
        [TEST_LIST_MESSAGES_DATA, "other_user", 1, 403],
    ],
)
@pytest.mark.e2e
def test_list_messages_api(session, client, input_data, user, report_id, expected_status_code):
    input_data.setup_and_commit(session)

    logged_user = input_data.get_by_id(user)

    remove_session()

    with client.session_transaction() as flask_session:
        flask_session["user_id"] = logged_user.id if logged_user else None

    res = client.get(f"/api/v1/reports/{report_id}/messages")

    assert res.status_code == expected_status_code

    if expected_status_code == 200:
        payload = res.get_json()

        assert isinstance(payload, list)
        assert len(payload) == 1
        assert payload[0]["body"] == "Hello, this is a test message."
        assert payload[0]["report_id"] == report_id
        assert payload[0]["sender"]["id"] == logged_user.id

    if expected_status_code == 401:
        assert res.get_json()["error"] == "Authentication required."

    if expected_status_code == 403:
        assert res.get_json()["error"] == "You do not have access to this report."