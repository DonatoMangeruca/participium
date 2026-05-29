from __future__ import annotations

from datetime import datetime

import pytest

from tests.integration.fixtures import (
    TestSession,
    create_category,
    create_report,
    create_report_follower,
    create_report_photo,
    create_status_entry,
    create_user,
)
from tests.integration.fixtures import session, TestData
from participium.models.enums import ReportStatus, Role
from participium.models import Report, ReportFollower, ReportPhoto, ReportStatusHistory, User, Category
from participium.repositories.report_repository import ReportRepository


@pytest.mark.integration
class TestReportRepository:
    @pytest.fixture
    def repository(self, session):
        return ReportRepository(session)
    
    TEST_INPUT_DATA = TestData({
        "category1": (Category, {
            "id": 1,
            "name": "category_name1",
            "is_active": True
        }),
        "category2": (Category, {
            "id": 2,
            "name": "category_name2",
            "is_active": False
        }),
        "user1": (User, {
            "id": 1,
            "username": "username1",
            "email": "user1@mail.com",
            "first_name": "first_name1",
            "last_name": "last_name1",
            "password_hash": "pass_hash1"
        }),
        "user2": (User, {
            "id": 2,
            "username": "username2",
            "email": "user2@mail.com",
            "first_name": "first_name2",
            "last_name": "last_name2",
            "password_hash": "pass_hash2"
        }),
        "user3": (User, {
            "id": 3,
            "username": "username3",
            "email": "user3@mail.com",
            "first_name": "first_name3",
            "last_name": "last_name3",
            "password_hash": "pass_hash3"
        }),
        "report1": (Report, {
            "id": 1,
            "title": "report_title",
            "description": "description",
            "category": "category1",
            "latitude": 10.0,
            "longitude": 10.0,
            "status": ReportStatus.RESOLVED,
            "created_at": datetime.fromisoformat("2000-01-01"),
            "reporter": "user1"
        }),
        "report2": (Report, {
            "id": 2,
            "title": "report_title",
            "description": "description",
            "category": "category2",
            "latitude": 10.0,
            "longitude": 10.0,
            "status": ReportStatus.IN_PROGRESS,
            "created_at": datetime.fromisoformat("2001-01-01"),
            "reporter": "user1"
        }),
        "report3": (Report, {
            "id": 3,
            "title": "report_title",
            "description": "description",
            "category": "category2",
            "latitude": 10.0,
            "longitude": 10.0,
            "status": ReportStatus.REJECTED,
            "created_at": datetime.fromisoformat("2002-01-01"),
            "reporter": "user2"
        }),
        "report4": (Report, {
            "id": 4,
            "title": "report_title",
            "description": "description",
            "category": "category1",
            "latitude": 10.0,
            "longitude": 10.0,
            "status": ReportStatus.PENDING_APPROVAL,
            "created_at": datetime.fromisoformat("2003-01-01"),
            "reporter": "user2"
        }),
        "report5": (Report, {
            "id": 5,
            "title": "report_title",
            "description": "description",
            "category": "category2",
            "latitude": 10.0,
            "longitude": 10.0,
            "status": ReportStatus.PENDING_APPROVAL,
            "created_at": datetime.fromisoformat("2004-01-01"),
            "reporter": "user1"
        }),
        "follower1": (ReportFollower, {
            "report": "report1",
            "user": "user1"
        }),
        "follower2": (ReportFollower, {
            "report": "report2",
            "user": "user1"
        }),
        "follower3": (ReportFollower, {
            "report": "report1",
            "user": "user2"
        })
    })

    @pytest.mark.parametrize(
        ["report"],
        [
            [Report(
                id=6,
                title="title",
                description="description",
                latitude=10.0,
                longitude=10.0,
                category_id=1
            )]
        ],
    )
    def test_add(
        self, session, repository,
        report
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)

        added_report = repository.add(report)
        session.commit()

        retrieved = session.get(Report, added_report.id)

        assert retrieved is not None
        assert retrieved.id == added_report.id
        assert retrieved.reporter_id == added_report.reporter_id
        assert retrieved.category_id == added_report.category_id
        assert retrieved.status == added_report.status

    @pytest.mark.parametrize(
        ["photo"],
        [
            [ReportPhoto(
                report_id=1,
                file_path="file_path",
                original_filename="file.jpg"
            )]
        ]
    )
    def test_add_photo(
        self, session, repository,
        photo
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)

        added_photo = repository.add_photo(photo)
        session.commit()

        saved_photo = session.get(ReportPhoto, added_photo.id)

        assert saved_photo is not None
        assert saved_photo.id == added_photo.id
        assert saved_photo.report_id == added_photo.report_id

    @pytest.mark.parametrize(
        ["status_entry"],
        [
            [ReportStatusHistory(
                report_id=1,
                changed_by_id=1,
                previous_status=ReportStatus.ASSIGNED,
                new_status=ReportStatus.IN_PROGRESS,
            )]
        ]
    )
    def test_add_status_entry(
        self, session, repository,
        status_entry
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        added_entry = repository.add_status_entry(status_entry)
        session.commit()

        saved_entry = session.get(ReportStatusHistory, added_entry.id)

        assert saved_entry is not None
        assert saved_entry.id == added_entry.id
        assert saved_entry.report_id == added_entry.report_id
        assert saved_entry.changed_by_id == added_entry.changed_by_id

    @pytest.mark.parametrize(
        ["follower"],
        [
            [ReportFollower(
                report_id=3,
                user_id=3
            )]
        ]
    )
    def test_add_follower(
        self, session, repository,
        follower
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)

        added_follower = repository.add_follower(follower)
        session.commit()

        saved_follower = session.get(ReportFollower, added_follower.id)

        assert saved_follower is not None
        assert saved_follower.report_id == added_follower.report_id
        assert saved_follower.user_id == added_follower.user_id

    @pytest.mark.parametrize(
        ["report_id", "user_id", "expected_follower"],
        [
            [1, 1, "follower1"],
            [2, 1, "follower2"],
            [3, 3, None]
        ],
    )
    def test_get_follower(
        self, session, repository,
        report_id, user_id, expected_follower
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        expected_follower = self.TEST_INPUT_DATA.get_by_id(expected_follower)

        follower = repository.get_follower(report_id, user_id)

        if not expected_follower: assert follower is None
        else:
            assert follower.id == expected_follower.id
    
    @pytest.mark.parametrize(
        ["follower"],
        [
            ["follower1"],
            ["follower2"],
            ["follower3"],
        ]
    )
    def test_remove_follower(
        self, session, repository,
        follower
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        to_remove = self.TEST_INPUT_DATA.get_by_id(follower)

        repository.remove_follower(to_remove)
        session.commit()

        removed = session.get(ReportFollower, to_remove.id)

        assert removed is None

    @pytest.mark.parametrize(
        ["id", "expected_report"],
        [
            [1, "report1"],
            [2, "report2"],
            [6, None]
        ]
    )
    def test_get_by_id(
        self, session, repository,
        id, expected_report
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        expected_report = self.TEST_INPUT_DATA.get_by_id(expected_report)

        retrieved = repository.get_by_id(id)

        if expected_report is None:
            assert retrieved is None
        else:
            assert expected_report.id == retrieved.id

    @pytest.mark.parametrize(
        ["public_only", "category_id", "status", "date_from", "date_to", "sort", "expected_reports"],
        [
            [False, None, None, None, None, None, ["report5", "report4", "report3", "report2", "report1"]],
            [True, None, None, None, None, None, ["report2", "report1"]],
            [False, 1, None, None, None, None, ["report4", "report1"]],
            [False, None, ReportStatus.REJECTED, None, None, None, ["report3"]],
            [False, None, None, datetime.fromisoformat("2001-02-02"), None, None, ["report5", "report4", "report3"]],
            [False, None, None, None, datetime.fromisoformat("2001-02-02"), None, ["report2", "report1"]],
            [False, None, None, None, None, "asc", ["report1", "report2", "report3", "report4", "report5"]]
        ]
    )
    def test_list_reports(
        self, session, repository,
        public_only, category_id, status,
        date_from, date_to, sort, expected_reports
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        expected_reports = [self.TEST_INPUT_DATA.get_by_id(report) for report in expected_reports]

        retrieved = repository.list_reports(
            public_only=public_only,
            category_id=category_id,
            status=status,
            date_from=date_from,
            date_to=date_to,
            sort=sort
        )

        assert len(retrieved) == len(expected_reports)
        for ret, report in zip(retrieved, expected_reports):
            assert ret.id == report.id

    @pytest.mark.parametrize(
        ["user_id", "expected_reports"],
        [
            [1, ["report1", "report2", "report5"]],
            [2, ["report3", "report4"]],
            [3, []]
        ]
    )
    def test_list_user_reports(
        self, session, repository,
        user_id, expected_reports
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        expected_reports = [self.TEST_INPUT_DATA.get_by_id(report) for report in expected_reports]

        retrieved = repository.list_user_reports(user_id)

        assert len(retrieved) == len(expected_reports)
        for report in retrieved:
            assert report in expected_reports

    @pytest.mark.parametrize(
        ["category_id", "date_from", "date_to", "expected_reports"],
        [
            [1, None, None, ["report4"]],
            [2, None, None, ["report5"]],
            [None, datetime.fromisoformat("2003-02-02"), None, ["report5"]],
            [None, None, datetime.fromisoformat("2003-02-02"), ["report4"]]
        ]
    )
    def test_list_pending(
        self, session, repository,
        category_id, date_from, date_to, expected_reports
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        expected_reports = [self.TEST_INPUT_DATA.get_by_id(report) for report in expected_reports]

        retrieved = repository.list_pending(category_id, date_from, date_to)

        assert len(retrieved) == len(expected_reports)
        for report in retrieved:
            assert report in expected_reports

    @pytest.mark.parametrize(
        ["category_id", "expected_reports"],
        [
            [1, ["report1"]],
            [2, ["report2", "report3"]],
            [3, []],
            [None, ["report1", "report2", "report3"]]
        ]
    )
    def test_list_for_category(
        self, session, repository,
        category_id, expected_reports
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        expected_reports = [self.TEST_INPUT_DATA.get_by_id(report) for report in expected_reports]

        retrieved = repository.list_for_category(category_id)

        assert len(retrieved) == len(expected_reports)
        for report in retrieved:
            assert report in expected_reports

    @pytest.mark.parametrize(
        ["role", "category_id", "expected_reports"],
        [
            [Role.OPERATOR, 1, ["report1"]],
            [Role.OPERATOR, 2, ["report2", "report3"]],
            [None, None, ["report1", "report2", "report3"]],
            [Role.OPERATOR, None, ["report1", "report2", "report3"]],
        ]
    )
    def test_list_operator_reports(
        self, session, repository,
        role, category_id, expected_reports
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        expected_reports = [self.TEST_INPUT_DATA.get_by_id(report) for report in expected_reports]

        retrieved = repository.list_operator_reports(role, category_id)

        assert len(retrieved) == len(expected_reports)
        for report in retrieved:
            assert report in expected_reports

    @pytest.mark.parametrize(
        ["report_id", "expected_followers"],
        [
            [1, ["follower1", "follower3"]],
            [2, ["follower2"]],
            [3, []]
        ]
    )
    def test_list_followers(
        self, session, repository,
        report_id, expected_followers
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        expected_followers = [self.TEST_INPUT_DATA.get_by_id(follower) for follower in expected_followers]

        retrieved = repository.list_followers(report_id)

        assert len(retrieved) == len(expected_followers)
        for follower in retrieved:
            assert follower in expected_followers

    @pytest.mark.parametrize(
        ["expected_reports"],
        [
            [["report1", "report2", "report3", "report4", "report5"]]
        ]
    )
    def test_list_all(
        self, session, repository,
        expected_reports
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        expected_reports = [self.TEST_INPUT_DATA.get_by_id(report) for report in expected_reports]

        retrieved = repository.list_all()

        assert len(retrieved) == len(expected_reports)
        for report in retrieved:
            assert report in expected_reports
"""
    def test_list_all(self):
        user = create_user()
        category = create_category()

        self.session.add_all([user, category])
        self.session.commit()

        report_1 = create_report(
            reporter_id=user.id,
            category_id=category.id,
            title="Report 1",
            created_at=datetime(2026, 3, 1, 10, 0, 0),
        )
        report_2 = create_report(
            reporter_id=user.id,
            category_id=category.id,
            title="Report 2",
            created_at=datetime(2026, 3, 20, 10, 0, 0),
        )

        self.session.add_all([report_1, report_2])
        self.session.commit()

        result = self.repository.list_all()

        assert len(result) == 2
        assert [report.title for report in result] == ["Report 2", "Report 1"]

"""