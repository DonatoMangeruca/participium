import pytest

from participium.core.security import hash_password
from participium.database import remove_session
from participium.models import Category, Message, Report, User
from participium.models.enums import ReportStatus, Role
from tests.e2e.fixtures import application, client, session
from tests.integration.fixtures import TestData

TEST_SEND_MESSAGE_DATA = TestData(
    {
        "citizen1": (
            User,
            {
                "id": 1,
                "username": "citizen_message_user",
                "first_name": "Citizen",
                "last_name": "One",
                "email": "citizen_message@example.com",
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
                "email": "other_message@example.com",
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
                "status": ReportStatus.ASSIGNED,
                "is_anonymous": False,
                "reporter_id": 1,
                "category_id": 1,
            },
        ),
        "operator1": (
            User,
            {
                "id": 3,
                "username": "operator_message_user",
                "first_name": "Operator",
                "last_name": "One",
                "email": "operator_message@example.com",
                "password_hash": hash_password("password123"),
                "role": Role.OPERATOR,
                "is_active": True,
                "is_email_verified": True,
                "email_notifications_enabled": True,
            },
        ),
        "message1": (
            Message,
            {
                "id": 1,
                "report_id": 1,
                "sender_id": 3,
                "recipient_id": 1,
                "body": "Initial operator message.",
            },
        ),
    }
)


@pytest.mark.parametrize(
    ["user", "report_id", "json_body", "expected_status_code"],
    [
        [None, 1, {"body": "Hello, this is a test message."}, 401],
        ["citizen1", 1, {"body": "Hello, this is a test message."}, 201],
        ["other_user", 1, {"body": "Hello, this is a test message."}, 403],
        ["citizen1", 1, {"body": ""}, 400],
    ],
)
@pytest.mark.e2e
def test_send_message_api(
        session,
        client,
        user,
        report_id,
        json_body,
        expected_status_code,
):
    TEST_SEND_MESSAGE_DATA.setup_and_commit(session)

    logged_user = TEST_SEND_MESSAGE_DATA.get_by_id(user)

    remove_session()

    if logged_user:
        with client.session_transaction() as flask_session:
            flask_session["user_id"] = logged_user.id

    res = client.post(
        f"/api/v1/reports/{report_id}/messages",
        json=json_body,
    )
    # debug
    print(res.status_code)
    print(res.get_json())

    assert res.status_code == expected_status_code

    if expected_status_code == 201:
        payload = res.get_json()

        assert payload["body"] == json_body["body"]
        assert payload["report_id"] == report_id
        assert payload["sender"]["id"] == logged_user.id

    if expected_status_code != 201:
        return
