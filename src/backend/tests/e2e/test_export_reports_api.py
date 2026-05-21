import pytest

from participium.core.security import hash_password
from participium.database import remove_session
from participium.models import Category, Report, User
from participium.models.enums import ReportStatus, Role
from tests.e2e.fixtures import application, client, session
from tests.integration.fixtures import TestData


TEST_EXPORT_REPORTS_DATA = TestData(
    {
        "citizen1": (
            User,
            {
                "id": 1,
                "username": "export_user",
                "first_name": "Export",
                "last_name": "User",
                "email": "export@example.com",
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
        "query_string",
        "expected_status_code",
    ],
    [
        [TEST_EXPORT_REPORTS_DATA, {}, 200],
        [
            TEST_EXPORT_REPORTS_DATA,
            {"status": "INVALID_STATUS"},
            400,
        ],
    ],
)
@pytest.mark.e2e
def test_export_reports_api(
    session,
    client,
    input_data,
    query_string,
    expected_status_code,
):
    input_data.setup_and_commit(session)

    remove_session()

    res = client.get(
        "/api/v1/reports/export",
        query_string=query_string,
    )

    assert res.status_code == expected_status_code

    if expected_status_code == 200:
        assert res.mimetype == "text/csv"

        csv_content = res.data.decode()

        assert "Broken streetlight" in csv_content
        assert "Roads" in csv_content
        assert "In Progress" in csv_content

        assert (
            res.headers["Content-Disposition"]
            == "attachment; filename=participium_reports.csv"
        )

    if expected_status_code == 400:
        assert "error" in res.get_json()