import pytest
from tests.e2e.fixtures import session, application, client
from tests.integration.fixtures import TestData
from participium.models import User, Report, Category
from participium.models.enums import Role, ReportStatus

TEST_REPORT_DETAIL_DATA = TestData({
    "category1": (Category, {
        "name": "category_name1",
        "is_active": True
    }),
    "category2": (Category, {
        "name": "category_name2",
        "is_active": True
    }),
    "citizen1": (User, {
        "username": "citizen_username1",
        "email": "citizen1@mail.com",
        "first_name": "citizen_first1",
        "last_name": "citizen_last1",
        "password_hash": "pass_hash1"
    }),
    "citizen2": (User, {
        "username": "citizen_username2",
        "email": "citizen2@mail.com",
        "first_name": "citizen_first2",
        "last_name": "citizen_last2",
        "password_hash": "pass_hash2"
    }),
    "operator1": (User, {
        "username": "operator_username1",
        "email": "operator1@mail.com",
        "first_name": "operator_first1",
        "last_name": "operator_last1",
        "password_hash": "pass_hash3",
        "role": Role.OPERATOR,
        "category": "category1"
    }),
    "operator2": (User, {
        "username": "operator_username2",
        "email": "operator2@mail.com",
        "first_name": "operator_first2",
        "last_name": "operator_last2",
        "password_hash": "pass_hash4",
        "role": Role.OPERATOR,
        "category": "category2"
    }),
    "admin1": (User, {
        "username": "admin_username1",
        "email": "admin1@mail.com",
        "first_name": "citizen_first1",
        "last_name": "citizen_last1",
        "password_hash": "pass_hash4",
        "role": Role.ADMIN
    }),
    "report1": (Report, {
        "id": 1,
        "title": "report_title1",
        "description": "report_description1",
        "latitude": 10.0,
        "longitude": 10.0,
        "category": "category1",
        "status": ReportStatus.PENDING_APPROVAL,
        "reporter": "citizen1"
    }),
    "report2": (Report, {
        "id": 2,
        "title": "report_title2",
        "description": "report_description2",
        "latitude": 10.0,
        "longitude": 10.0,
        "category": "category1",
        "status": ReportStatus.ASSIGNED,
        "reporter": "citizen1"
    }),
    "report3": (Report, {
        "id": 3,
        "title": "report_title3",
        "description": "report_description3",
        "latitude": 10.0,
        "longitude": 10.0,
        "category": "category1",
        "status": ReportStatus.RESOLVED,
        "reporter": "citizen2"
    }),
    "report4": (Report, {
        "id": 4,
        "title": "report_title4",
        "description": "report_description4",
        "latitude": 10.0,
        "longitude": 10.0,
        "category": "category1",
        "status": ReportStatus.REJECTED,
        "reporter": "citizen2"
    }),
    "report5": (Report, {
        "id": 5,
        "title": "report_title5",
        "description": "report_description5",
        "latitude": 10.0,
        "longitude": 10.0,
        "category": "category1",
        "status": ReportStatus.IN_PROGRESS,
        "reporter": "citizen2"
    }),
    "report6": (Report, {
        "id": 6,
        "title": "report_title6",
        "description": "report_description6",
        "latitude": 10.0,
        "longitude": 10.0,
        "category": "category2",
        "status": ReportStatus.PENDING_APPROVAL,
        "reporter": "citizen1"
    }),
    "report7": (Report, {
        "id": 7,
        "title": "report_title7",
        "description": "report_description7",
        "latitude": 10.0,
        "longitude": 10.0,
        "category": "category2",
        "status": ReportStatus.REJECTED,
        "reporter": "citizen2"
    }),
    "report8": (Report, {
        "id": 8,
        "title": "report_title8",
        "description": "report_description8",
        "latitude": 10.0,
        "longitude": 10.0,
        "category": "category2",
        "status": ReportStatus.RESOLVED,
        "reporter": "citizen2"
    }),
})

@pytest.mark.parametrize(
    ["user", "report_id", "expected_status_code"],
    [
        ["citizen1", 1, 200],
        ["citizen1", 3, 200],
        ["operator1", 8, 200],
        ["operator1", 2, 200],
        ["operator2", 7, 200],
        ["operator2", 3, 200],
        ["admin1", 1, 200],
        ["admin1", 2, 200],
        ["admin1", 7, 200],
        ["admin1", 8, 200],
        [None, 3, 200],
        [None, 1, 403],
        ["citizen1", 7, 403],
        ["operator1", 7, 403],
        ["operator2", 4, 403],
        ["admin1", 10, 404]
    ]
)
def test_report_detail(session, client, user, report_id, expected_status_code):
    TEST_REPORT_DETAIL_DATA.setup_and_commit(session)
    logged_user = TEST_REPORT_DETAIL_DATA.get_by_id(user)
    with client.session_transaction() as sess:
        sess["user_id"] = logged_user.id if logged_user else None
    
    res = client.get(f"/api/v1/reports/{report_id}")
    assert res.status_code == expected_status_code
    if expected_status_code == 200:
        received_report = res.get_json()
        report = session.get(Report, report_id)
        assert received_report["id"] == report.id