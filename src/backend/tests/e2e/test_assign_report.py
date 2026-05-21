import pytest

from tests.e2e.fixtures import session, application, client
from tests.integration.fixtures import TestData
from sqlalchemy import select
from flask import g
import flask

from participium.core.auth import login_user, current_user
from participium.core.exceptions import AuthenticationError, AuthorizationError, NotFoundError
from participium.models import User, Report, Category, ReportStatusHistory
from participium.models.enums import Role, ReportStatus

TEST_ASSIGN_REPORT_DATA = TestData({
    "citizen1": (User, {
        "username": "username1",
        "email": "user1@mail.com",
        "first_name": "first_name1",
        "last_name": "last_name1",
        "password_hash": "pass_hash1",
        "role": Role.CITIZEN
    }),
    "category1": (Category, {
        "name": "category_name1",
        "is_active": True
    }),
    "category2": (Category, {
        "name": "category_name2",
        "is_active": True
    }),
    "operator1": (User, {
        "username": "username2",
        "email": "user2@mail.com",
        "first_name": "first_name2",
        "last_name": "last_name2",
        "password_hash": "pass_hash2",
        "role": Role.OPERATOR,
        "category": "category1"
    }),
    "operator2": (User, {
        "username": "username3",
        "email": "user3@mail.com",
        "first_name": "first_name3",
        "last_name": "last_name3",
        "password_hash": "pass_hash3",
        "role": Role.OPERATOR,
        "category": "category2"
    }),
    "report1": (Report, {
        "id": 1,
        "title": "report_title",
        "description": "report_description",
        "latitude": 10.0,
        "longitude": 30.0,
        "is_anonymous": False,
        "category": "category1"
    }),
    "report2": (Report, {
        "id": 2,
        "title": "report_title2",
        "description": "report_description2",
        "latitude": 20.0,
        "longitude": 40.0,
        "is_anonymous": False,
        "category": "category1",
        "status": ReportStatus.ASSIGNED
    })
})

@pytest.mark.parametrize(
    ["input_data", "user", "report_id", "expected_status_code"],
    [
        [TEST_ASSIGN_REPORT_DATA, "operator1", 1, 200],
        [TEST_ASSIGN_REPORT_DATA, "operator1", 2, 400],
        [TEST_ASSIGN_REPORT_DATA, "operator2", 1, 403],
        [TEST_ASSIGN_REPORT_DATA, "citizen1", 1, 403],
        [TEST_ASSIGN_REPORT_DATA, "operator1", 3, 404],
        [TEST_ASSIGN_REPORT_DATA, None, 1, 401],
    ]
)
def test_assign_report(session, client, input_data, user, report_id, expected_status_code):
    input_data.setup_and_commit(session)
    logged_user = input_data.get_by_id(user)
    
    with client.session_transaction() as sess:
        sess["user_id"] = logged_user.id if logged_user else None
    
    res = client.post(f"/api/v1/operator/reports/{report_id}/assign")
    assert res.status_code == expected_status_code
    
    if expected_status_code == 200:
        report = session.get(Report, report_id)
        assert report.status == ReportStatus.ASSIGNED
        report_history = session.scalar(select(ReportStatusHistory).where(ReportStatusHistory.changed_by_id == logged_user.id))
        assert report_history is not None
        assert report_history.previous_status == ReportStatus.PENDING_APPROVAL
        assert report_history.new_status == ReportStatus.ASSIGNED