from io import BytesIO

import pytest
from sqlalchemy import func, select

from participium.models import Category, Report, ReportPhoto, ReportStatusHistory, User
from participium.models.enums import ReportStatus, Role
from participium.services.storage_service import StorageService
from tests.e2e.fixtures import application, client, session
from tests.integration.fixtures import TestData


TEST_CREATE_REPORT_DATA = TestData(
    {
        "citizen1": (
            User,
            {
                "id": 1,
                "username": "citizen1uname",
                "email": "citizen1@mail.com",
                "first_name": "CitizenName",
                "last_name": "Onename",
                "password_hash": "pass_hash1",
                "role": Role.CITIZEN,
            },
        ),
        "operator1": (
            User,
            {
                "id": 2,
                "username": "operator1name",
                "email": "operator1@mail.com",
                "first_name": "Operatorname",
                "last_name": "One",
                "password_hash": "pass_hash2",
                "role": Role.OPERATOR,
            },
        ),
        "category1": (
            Category,
            {
                "id": 1,
                "name": "Road maintenance",
                "is_active": True,
            },
        ),
        "inactive_category": (
            Category,
            {
                "id": 2,
                "name": "Inactive category",
                "is_active": False,
            },
        ),
    }
)


def _valid_report_form(category_id: int):
    return {
        "title": "Broken street light",
        "description": "The light is broken near the park.",
        "category_id": str(category_id),
        "latitude": "45.0703",
        "longitude": "7.6869",
        "is_anonymous": "false",
        "photos": [(BytesIO(b"fake image content"), "street-light.jpg")],
    }


@pytest.mark.parametrize(
    ["user", "payload_override", "expected_status_code"],
    [
        ["citizen1", {}, 201],
        ["operator1", {}, 403],
        [None, {}, 401],
        ["citizen1", {"title": ""}, 400],
        ["citizen1", {"photos": []}, 400],
        ["citizen1", {"category_id": "2"}, 400],
        ["citizen1", {"category_id": "999"}, 400],
    ],
)
@pytest.mark.e2e
def test_create_report_api(
    application,
    session,
    client,
    user,
    payload_override,
    expected_status_code,
):
    application.extensions["container"].storage_service = StorageService()

    TEST_CREATE_REPORT_DATA.setup_and_commit(session)

    logged_user = TEST_CREATE_REPORT_DATA.get_by_id(user)

    if logged_user:
        with client.session_transaction() as sess:
            sess["user_id"] = logged_user.id

    data = _valid_report_form(category_id=1)

    for key, value in payload_override.items():
        data[key] = value

    res = client.post(
        "/api/v1/reports",
        data=data,
        content_type="multipart/form-data",
    )

    assert res.status_code == expected_status_code

    if expected_status_code != 201:
        assert session.scalar(select(func.count()).select_from(Report)) == 0
        return

    body = res.get_json()

    assert body["title"] == data["title"]
    assert body["description"] == data["description"]
    assert body["category"]["id"] == 1
    assert body["status"] == ReportStatus.PENDING_APPROVAL.value
    assert body["reporter"]["id"] == logged_user.id
    assert body["latitude"] == float(data["latitude"])
    assert body["longitude"] == float(data["longitude"])
    assert len(body["photos"]) == 1
    assert body["photos"][0]["file_path"] == "simulated-file"

    report = session.get(Report, body["id"])

    assert report is not None
    assert report.title == data["title"]
    assert report.description == data["description"]
    assert report.category_id == 1
    assert report.reporter_id == logged_user.id
    assert report.status == ReportStatus.PENDING_APPROVAL

    report_photo = session.scalar(
        select(ReportPhoto).where(ReportPhoto.report_id == report.id)
    )

    assert report_photo is not None
    assert report_photo.original_filename == "street-light.jpg"
    assert report_photo.file_path == "simulated-file"
    assert report_photo.content_type == "image/jpeg"

    report_history = session.scalar(
        select(ReportStatusHistory).where(ReportStatusHistory.report_id == report.id)
    )

    assert report_history is not None
    assert report_history.previous_status is None
    assert report_history.new_status == ReportStatus.PENDING_APPROVAL
    assert report_history.changed_by_id == logged_user.id