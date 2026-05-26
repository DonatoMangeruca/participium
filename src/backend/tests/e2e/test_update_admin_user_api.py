import pytest

from participium.core.security import hash_password
from participium.database import remove_session
from participium.models import User
from participium.models.enums import Role
from tests.e2e.fixtures import application, client, session
from tests.integration.fixtures import TestData


TEST_UPDATE_ADMIN_USER_DATA = TestData(
    {
        "admin1": (
            User,
            {
                "id": 1,
                "username": "admin_update_user",
                "first_name": "Admin",
                "last_name": "One",
                "email": "admin_update@example.com",
                "password_hash": hash_password("password123"),
                "role": Role.ADMIN,
                "is_active": True,
                "is_email_verified": True,
                "email_notifications_enabled": True,
            },
        ),
        "citizen1": (
            User,
            {
                "id": 2,
                "username": "citizen_update_user",
                "first_name": "Citizen",
                "last_name": "One",
                "email": "citizen_update@example.com",
                "password_hash": hash_password("password123"),
                "role": Role.CITIZEN,
                "is_active": True,
                "is_email_verified": True,
                "email_notifications_enabled": True,
            },
        ),
        "operator1": (
            User,
            {
                "id": 3,
                "username": "operator_update_user",
                "first_name": "Operator",
                "last_name": "One",
                "email": "operator_update@example.com",
                "password_hash": hash_password("password123"),
                "role": Role.OPERATOR,
                "is_active": True,
                "is_email_verified": True,
                "email_notifications_enabled": True,
            },
        ),
    }
)


@pytest.mark.parametrize(
    [
        "logged_user",
        "target_user_id",
        "json_body",
        "expected_status_code",
    ],
    [
        [
            "admin1",
            2,
            {
                "first_name": "Updated",
                "last_name": "Citizen",
                "is_active": True,
                "email_notifications_enabled": False,
            },
            200,
        ],
        [
            None,
            2,
            {
                "first_name": "Updated",
            },
            401,
        ],
        [
            "citizen1",
            2,
            {
                "first_name": "Updated",
            },
            403,
        ],
        [
            "admin1",
            999,
            {
                "first_name": "Updated",
            },
            404,
        ],
        [
            "admin1",
            2,
            {
                "role": "INVALID_ROLE",
            },
            400,
        ],
    ],
)
@pytest.mark.e2e
def test_update_admin_user_api(
    session,
    client,
    logged_user,
    target_user_id,
    json_body,
    expected_status_code,
):
    TEST_UPDATE_ADMIN_USER_DATA.setup_and_commit(session)

    user = TEST_UPDATE_ADMIN_USER_DATA.get_by_id(logged_user)

    remove_session()

    if user:
        with client.session_transaction() as flask_session:
            flask_session["user_id"] = user.id

    res = client.put(
        f"/api/v1/admin/users/{target_user_id}",
        json=json_body,
    )

    assert res.status_code == expected_status_code

    if expected_status_code == 200:
        payload = res.get_json()

        assert payload["id"] == target_user_id
        assert payload["first_name"] == "Updated"
        assert payload["last_name"] == "Citizen"
        assert payload["is_active"] is True
        assert payload["email_notifications_enabled"] is False

    if expected_status_code != 200:
        assert "error" in res.get_json()