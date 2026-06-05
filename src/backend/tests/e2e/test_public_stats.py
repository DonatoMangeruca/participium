import pytest
from tests.e2e.fixtures import session, application, client
from tests.integration.fixtures import TestData
from datetime import datetime

from participium.models import Report, Category
from participium.models.enums import ReportStatus

TEST_PUBLIC_STATS_DATA = TestData({
    "category1": (Category, {
        "name": "category_name1"
    }),
    "category2": (Category, {
        "name": "category_name2"
    }),
    "category3": (Category, {
        "name": "category_name3"
    }),
    "report1": (Report, {
        "title": "report_title1",
        "description": "report_description1",
        "latitude": 10.0,
        "longitude": 10.0,
        "status": ReportStatus.RESOLVED,
        "category": "category1",
        "created_at": datetime.fromisoformat("2020-01-01")
    }),
    "report2": (Report, {
        "title": "report_title2",
        "description": "report_description2",
        "latitude": 10.0,
        "longitude": 10.0,
        "status": ReportStatus.ASSIGNED,
        "category": "category2",
        "created_at": datetime.fromisoformat("2020-10-10")
    }),
    "report3": (Report, {
        "title": "report_title3",
        "description": "report_description3",
        "latitude": 10.0,
        "longitude": 10.0,
        "status": ReportStatus.RESOLVED,
        "category": "category3",
        "created_at": datetime.fromisoformat("2020-12-01")
    }),
    "report4": (Report, {
        "title": "report_title4",
        "description": "report_description4",
        "latitude": 10.0,
        "longitude": 10.0,
        "status": ReportStatus.REJECTED,
        "category": "category3",
        "created_at": datetime.fromisoformat("2021-10-24")
    })
})

@pytest.mark.implementation_bug(
    reason="Invalid granularity does not result in expection 400"
)
@pytest.mark.parametrize(
    ["granularity", "expected_status_code", "expected_reports", "expected_categories"],
    [
        ["day", 200, ["report1", "report2", "report3"], {"category_name1": 1, "category_name2": 1, "category_name3": 1}],
        ["week", 200, ["report1", "report2", "report3"], {"category_name1": 1, "category_name2": 1, "category_name3": 1}],
        ["month", 200, ["report1", "report2", "report3"], {"category_name1": 1, "category_name2": 1, "category_name3": 1}],
        ["invalid_granularity", 400, [], {}]
    ]
)
def test_public_stats(session, client, granularity, expected_status_code, expected_reports, expected_categories):
    TEST_PUBLIC_STATS_DATA.setup_and_commit(session)
    res = client.get("/api/v1/stats/public", data={"granularity": granularity})
    assert res.status_code == expected_status_code
    if expected_status_code == 200:
        reports = [TEST_PUBLIC_STATS_DATA.get_by_id(report) for report in expected_reports]
        stats = res.get_json()
        assert len(reports) == stats["total_reports"]
        for k, v in expected_categories.items():
            assert k in stats["reports_by_category"]
            assert stats["reports_by_category"][k] == v