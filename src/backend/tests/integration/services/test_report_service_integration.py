from __future__ import annotations

import pytest
from datetime import datetime
from unittest.mock import MagicMock
from io import BytesIO
from werkzeug.datastructures import FileStorage

from tests.integration.fixtures import session, TestData

from participium.models.user import User
from participium.models.category import Category
from participium.models.report import Report, ReportStatusHistory
from participium.models.enums import Role, ReportStatus

from participium.repositories import ReportRepository, CategoryRepository
from participium.services.report_service import ReportService
from participium.core.exceptions import NotFoundError, AuthorizationError, ValidationError


class TestReportService:

    @pytest.fixture
    def report_repository(self, session):
        return ReportRepository(session)

    @pytest.fixture
    def category_repository(self, session):
        return CategoryRepository(session)

    @pytest.fixture
    def storage_service(self):
        mock = MagicMock()
        mock.save.return_value = "photo_path.jpg"
        return mock

    @pytest.fixture
    def notification_service(self):
        return MagicMock()

    @pytest.fixture
    def service(
        self,
        session,
        report_repository,
        category_repository,
        storage_service,
        notification_service,
    ):
        return ReportService(
            session,
            report_repository,
            category_repository,
            storage_service=storage_service,
            notification_service=notification_service,
        )

    TEST_INPUT_DATA = TestData({
        "category1": (Category, {
            "id": 1,
            "name": "Active Category",
            "is_active": True,
        }),
        "category2": (Category, {
            "id": 2,
            "name": "Inactive Category",
            "is_active": False,
        }),
        "user1": (User, {
            "id": 1,
            "username": "citizen1",
            "email": "citizen1@mail.com",
            "first_name": "Citizen",
            "last_name": "One",
            "password_hash": "hash",
            "role": Role.CITIZEN,
        }),
        "user2": (User, {
            "id": 2,
            "username": "operator1",
            "email": "operator@mail.com",
            "first_name": "Operator",
            "last_name": "One",
            "password_hash": "hash",
            "role": Role.OPERATOR,
            "category": "category1",
        }),
        "user3": (User, {
            "id": 3,
            "username": "admin1",
            "email": "admin@mail.com",
            "first_name": "Admin",
            "last_name": "One",
            "password_hash": "hash",
            "role": Role.ADMIN,
        }),
        "user4": (User, {
            "id": 4,
            "username": "othercitizen",
            "email": "other@mail.com",
            "first_name": "Other",
            "last_name": "Citizen",
            "password_hash": "hash",
            "role": Role.CITIZEN,
        }),
        "report1": (Report, {
            "id": 1,
            "title": "Public report",
            "description": "Description",
            "latitude": 10.0,
            "longitude": 20.0,
            "category": "category1",
            "reporter": "user1",
            "status": ReportStatus.RESOLVED,
            "created_at": datetime.fromisoformat("2024-01-01"),
        }),
        "report2": (Report, {
            "id": 2,
            "title": "Pending report",
            "description": "Description",
            "latitude": 10.0,
            "longitude": 20.0,
            "category": "category1",
            "reporter": "user1",
            "status": ReportStatus.PENDING_APPROVAL,
            "created_at": datetime.fromisoformat("2024-01-02"),
        }),
        "report3": (Report, {
            "id": 3,
            "title": "Assigned report",
            "description": "Description",
            "latitude": 10.0,
            "longitude": 20.0,
            "category": "category1",
            "reporter": "user1",
            "status": ReportStatus.ASSIGNED,
            "created_at": datetime.fromisoformat("2024-01-03"),
        }),
    })

    def test_get_report_success(self, service, session):
        self.TEST_INPUT_DATA.setup_and_commit(session)

        report = service.get_report(1)

        assert report.id == 1
        assert report.title == "Public report"

    def test_get_report_not_found(self, service):
        with pytest.raises(NotFoundError):
            service.get_report(999)

    @pytest.mark.parametrize(
        ["report", "user", "expected_exception"],
        [
            ["report1", None, None],
            ["report1", "user1", None],
            ["report2", "user1", None],
            ["report2", "user3", None],
            ["report2", "user4", AuthorizationError],
            ["report2", None, AuthorizationError],
        ],
    )
    def test_get_accessible_report(
        self,
        service,
        session,
        report,
        user,
        expected_exception,
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)

        report_obj = self.TEST_INPUT_DATA.get_by_id(report)
        user_obj = self.TEST_INPUT_DATA.get_by_id(user)

        if expected_exception:
            with pytest.raises(expected_exception):
                service.get_accessible_report(report_obj.id, user_obj)
        else:
            result = service.get_accessible_report(report_obj.id, user_obj)
            assert result.id == report_obj.id

    def test_list_public_reports(self, service, session):
        self.TEST_INPUT_DATA.setup_and_commit(session)

        reports = service.list_public_reports()

        assert len(reports) == 2
        assert {r.id for r in reports} == {1, 3}
            

    def test_list_user_reports(self, service, session):
        self.TEST_INPUT_DATA.setup_and_commit(session)

        user = self.TEST_INPUT_DATA.get_by_id("user1")

        reports = service.list_user_reports(user)

        assert len(reports) == 3
        assert all(report.reporter == user for report in reports)

    def test_create_report_success(self, service, session):
        self.TEST_INPUT_DATA.setup_and_commit(session)

        user = self.TEST_INPUT_DATA.get_by_id("user1")
        category = self.TEST_INPUT_DATA.get_by_id("category1")

        photo = FileStorage(
            stream=BytesIO(b"content"),
            filename="img.jpg",
            content_type="image/jpeg",
        )

        report = service.create_report(
            reporter=user,
            category_id=category.id,
            title="New Report",
            description="Description",
            latitude=45.0,
            longitude=9.0,
            photos=[photo],
        )

        assert report.id is not None
        assert report.reporter == user
        assert report.category == category
        assert report.status == ReportStatus.PENDING_APPROVAL
        assert len(report.photos) == 1
        assert report.photos[0].file_path == "photo_path.jpg"

        history = (
            session.query(ReportStatusHistory)
            .filter_by(report_id=report.id)
            .all()
        )

        assert len(history) == 1
        assert history[0].new_status == ReportStatus.PENDING_APPROVAL

    @pytest.mark.parametrize(
        ["category_id", "title", "description", "latitude", "longitude", "photos", "expected_message"],
        [
            [None, "Title", "Desc", 10.0, 20.0, ["photo"], "valid active category"],
            ["not-an-int", "Title", "Desc", 10.0, 20.0, ["photo"], "valid active category"],
            [2, "Title", "Desc", 10.0, 20.0, ["photo"], "valid active category"],
            [1, "", "Desc", 10.0, 20.0, ["photo"], "Title and description are required"],
            [1, "Title", "", 10.0, 20.0, ["photo"], "Title and description are required"],
            [1, "Title", "Desc", None, 20.0, ["photo"], "Latitude and longitude are required"],
            [1, "Title", "Desc", "abc", 20.0, ["photo"], "must be valid numbers"],
            [1, "Title", "Desc", 10.0, 20.0, [], "photo is required"],
            [1, "Title", "Desc", 10.0, 20.0, ["p1", "p2", "p3", "p4"], "at most 3 photos"],
        ],
    )
    def test_create_report_validation_errors(
        self,
        service,
        session,
        category_id,
        title,
        description,
        latitude,
        longitude,
        photos,
        expected_message,
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)

        user = self.TEST_INPUT_DATA.get_by_id("user1")

        real_photos = [
            FileStorage(stream=BytesIO(b"x"), filename=f"{p}.jpg")
            for p in photos
        ]

        with pytest.raises(ValidationError, match=expected_message):
            service.create_report(
                reporter=user,
                category_id=category_id,
                title=title,
                description=description,
                latitude=latitude,
                longitude=longitude,
                photos=real_photos,
            )

    def test_follow_and_unfollow_report(self, service, session):
        self.TEST_INPUT_DATA.setup_and_commit(session)

        user = self.TEST_INPUT_DATA.get_by_id("user1")
        report = self.TEST_INPUT_DATA.get_by_id("report1")

        service.follow_report(report.id, user)
        session.refresh(report)

        assert len(report.followers) == 1

        service.unfollow_report(report.id, user)
        session.refresh(report)

        assert len(report.followers) == 0

    def test_follow_private_report_raises_validation_error(self, service, session):
        self.TEST_INPUT_DATA.setup_and_commit(session)

        user = self.TEST_INPUT_DATA.get_by_id("user1")
        report = self.TEST_INPUT_DATA.get_by_id("report2")

        with pytest.raises(ValidationError, match="Only published reports can be followed"):
            service.follow_report(report.id, user)

    @pytest.mark.parametrize(
        ["report", "user", "expected_exception"],
        [
            ["report2", "user2", None],
            ["report2", "user3", None],
            ["report1", "user3", ValidationError],
            ["report2", "user1", AuthorizationError],
        ],
    )
    def test_assign_report(
        self,
        service,
        session,
        report,
        user,
        expected_exception,
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)

        report_obj = self.TEST_INPUT_DATA.get_by_id(report)
        user_obj = self.TEST_INPUT_DATA.get_by_id(user)

        if expected_exception:
            with pytest.raises(expected_exception):
                service.assign_report(report_obj.id, user_obj)
        else:
            updated = service.assign_report(report_obj.id, user_obj)
            assert updated.status == ReportStatus.ASSIGNED

    @pytest.mark.parametrize(
        ["report", "user", "new_status", "note", "expected_exception"],
        [
            ["report3", "user2", ReportStatus.IN_PROGRESS.value, "Started", None],
            ["report3", "user3", ReportStatus.RESOLVED.value, "Done", None],
            ["report3", "user1", ReportStatus.IN_PROGRESS.value, "Started", AuthorizationError],
            ["report3", "user3", "InvalidStatus", None, ValidationError],
            ["report3", "user3", ReportStatus.REJECTED.value, "", ValidationError],
        ],
    )
    def test_update_status(
        self,
        service,
        session,
        report,
        user,
        new_status,
        note,
        expected_exception,
    ):
        self.TEST_INPUT_DATA.setup_and_commit(session)

        report_obj = self.TEST_INPUT_DATA.get_by_id(report)
        user_obj = self.TEST_INPUT_DATA.get_by_id(user)

        if expected_exception:
            with pytest.raises(expected_exception):
                service.update_status(report_obj.id, user_obj, new_status, note=note)
        else:
            updated = service.update_status(report_obj.id, user_obj, new_status, note=note)
            assert updated.status == ReportStatus(new_status)

    def test_export_rows(self, service, session):
        self.TEST_INPUT_DATA.setup_and_commit(session)

        category = self.TEST_INPUT_DATA.get_by_id("category1")

        rows = service.export_rows(category_id=category.id)

        assert len(rows) >= 1
        assert rows[0]["title"] is not None

    @pytest.mark.parametrize(
    ["role", "operator_category_id", "report_category_id", "expected_exception"],
    [
        [Role.ADMIN, None, 1, None],
        [Role.CITIZEN, None, 1, AuthorizationError],
        [Role.OPERATOR, 1, 1, None],
        [Role.OPERATOR, 1, 2, AuthorizationError],
    ],
)
    def test_ensure_operator_category_access(
        self,
        service,
        role,
        operator_category_id,
        report_category_id,
        expected_exception,
    ):
        operator = MagicMock(spec=User)
        operator.role = role
        operator.category_id = operator_category_id

        report = MagicMock(spec=Report)
        report.category_id = report_category_id

        if expected_exception:
            with pytest.raises(AuthorizationError):
                service._ensure_operator_category_access(operator, report)
        else:
            service._ensure_operator_category_access(operator, report)
            
    def test_list_pending_and_operator_reports(self, service, session):
        self.TEST_INPUT_DATA.setup_and_commit(session)

        pending = service.list_pending_reports({})
        assert len(pending) == 1
        assert pending[0].id == 2

        operator = self.TEST_INPUT_DATA.get_by_id("user2")

        operator_reports = service.list_operator_reports(operator)

        assert len(operator_reports) == 2
        assert {r.id for r in operator_reports} == {1, 3}
        
    def test_get_accessible_report_operator_same_category(self, service, session):
        self.TEST_INPUT_DATA.setup_and_commit(session)

        report = self.TEST_INPUT_DATA.get_by_id("report2")  # PENDING_APPROVAL, quindi privato
        operator = self.TEST_INPUT_DATA.get_by_id("user2")  # OPERATOR, category1

        result = service.get_accessible_report(report.id, operator)

        assert result.id == report.id
        
    def test_follow_report_already_following(self, service, session):
        self.TEST_INPUT_DATA.setup_and_commit(session)

        user = self.TEST_INPUT_DATA.get_by_id("user1")
        report = self.TEST_INPUT_DATA.get_by_id("report1")

        service.follow_report(report.id, user)
        result = service.follow_report(report.id, user)

        assert result.id == report.id
        session.refresh(report)
        assert len(report.followers) == 1
        
    