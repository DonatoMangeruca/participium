import pytest

from tests.e2e.fixtures import session, client, application
from tests.integration.fixtures import TestData
from participium.models import User, Category, Report, Message
from participium.models.enums import Role, ReportStatus
from participium.core.auth import login_user

TEST_PENDING_REPORTS_DATA = TestData({
    "category1": (Category, {
        "name": "category_name1",
        "is_active": True
    }),
    "category2": (Category, {
        "name": "category_name2",
        "is_active": True
    }),
    "citizen1": (User, {
        "username": "username1",
        "email": "user1@mail.com",
        "first_name": "first_name1",
        "last_name": "last_name1",
        "password_hash": "pass_hash1",
        "role": Role.CITIZEN 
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
    "admin1": (User, {
        "username": "username4",
        "email": "user4@mail.com",
        "first_name": "first_name4",
        "last_name": "last_name4",
        "password_hash": "pass_hash4",
        "role": Role.ADMIN,
    }),
    "report1": (Report, {
        "title": "report_title1",
        "description": "report_description1",
        "latitude": 10.0,
        "longitude": 10.0,
        "status": ReportStatus.PENDING_APPROVAL,
        "category": "category1"
    }),
    "report2": (Report, {
        "title": "report_title2",
        "description": "report_description2",
        "latitude": 10.0,
        "longitude": 10.0,
        "status": ReportStatus.PENDING_APPROVAL,
        "category": "category1"
    }),
    "report3": (Report, {
        "title": "report_title3",
        "description": "report_description3",
        "latitude": 10.0,
        "longitude": 10.0,
        "status": ReportStatus.PENDING_APPROVAL,
        "category": "category2"
    }),
    "report4": (Report, {
        "title": "report_title4",
        "description": "report_description4",
        "latitude": 10.0,
        "longitude": 10.0,
        "status": ReportStatus.ASSIGNED,
        "category": "category2"
    })
})

@pytest.mark.parametrize(
    ["user", "parameters", "expected_status_code", "expected_reports"],
    [
        ["operator1", {}, 200, ["report1", "report2"]],
        ["operator2", {}, 200, ["report3"]],
        ["admin1", {}, 200, ["report1", "report2", "report3"]],
        [None, {}, 401, []],
        ["citizen1", {}, 403, []]
    ]
)
def test_pending_reports(session, client, user, parameters, expected_status_code, expected_reports):
    TEST_PENDING_REPORTS_DATA.setup_and_commit(session)
    logged_user = TEST_PENDING_REPORTS_DATA.get_by_id(user)
    with client.session_transaction() as sess:
        sess["user_id"] = logged_user.id if logged_user else None
    
    res = client.get("/api/v1/operator/reports/pending", data=parameters)
    assert res.status_code == expected_status_code
    if expected_status_code == 200:
        expected_report_ids = [TEST_PENDING_REPORTS_DATA.get_by_id(report).id for report in expected_reports]
        summary = res.get_json()
        retrieved_report_ids = [report["id"] for report in summary]
        assert len(expected_report_ids) == len(retrieved_report_ids)
        for report_id in retrieved_report_ids: assert report_id in expected_report_ids