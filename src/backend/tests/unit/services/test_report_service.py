import pytest
from unittest.mock import Mock

from participium.core.exceptions import (
    AuthorizationError,
    NotFoundError,
    ValidationError,
)
from participium.models.category import Category
from participium.models.enums import ReportStatus, Role
from participium.models.report import Report
from participium.models import ReportFollower
from participium.models.user import User
from participium.services.report_service import ReportService

from tests.unit.fixtures import session_mock


@pytest.mark.unit
class TestReportService:
    @pytest.fixture
    def report_repository(self):
        return Mock()

    @pytest.fixture
    def category_repository(self):
        return Mock()

    @pytest.fixture
    def storage_service(self):
        return Mock()

    @pytest.fixture
    def notification_service(self):
        return Mock()

    @pytest.fixture
    def service(
        self,
        session_mock,
        report_repository,
        category_repository,
        storage_service,
        notification_service,
    ):
        return ReportService(
            session=session_mock,
            report_repository=report_repository,
            category_repository=category_repository,
            storage_service=storage_service,
            notification_service=notification_service,
        )

    @pytest.mark.parametrize(
        ("report", "expected_exception"),
        [
            (
                Report(
                    id=10,
                    title="title",
                    description="description",
                ),
                None,
            ),
            (
                None,
                NotFoundError,
            ),
        ],
    )
    def test_get_report(
        self,
        service,
        report_repository,
        report,
        expected_exception,
    ):
        report_repository.get_by_id.return_value = report

        if expected_exception:
            with pytest.raises(expected_exception):
                service.get_report(10)

            return

        result = service.get_report(10)

        report_repository.get_by_id.assert_called_once_with(10)

        assert result == report

    @pytest.mark.parametrize(
        ("report_status", "user", "expected_exception"),
        [
            (
                ReportStatus.RESOLVED,
                None,
                None,
            ),
            (
                ReportStatus.PENDING_APPROVAL,
                None,
                AuthorizationError,
            ),
            (
                ReportStatus.PENDING_APPROVAL,
                User(
                    id=1,
                    role=Role.CITIZEN,
                ),
                None,
            ),
            (
                ReportStatus.PENDING_APPROVAL,
                User(
                    id=2,
                    role=Role.ADMIN,
                ),
                None,
            ),
            (
                ReportStatus.PENDING_APPROVAL,
                User(
                    id=3,
                    role=Role.OPERATOR,
                    category_id=20,
                ),
                None,
            ),
            (
                ReportStatus.PENDING_APPROVAL,
                User(
                    id=4,
                    role=Role.OPERATOR,
                    category_id=21,
                ),
                AuthorizationError,
            ),
        ],
    )
    def test_get_accessible_report(
        self,
        service,
        report_repository,
        report_status,
        user,
        expected_exception,
    ):
        report = Report(
            id=10,
            title="title",
            description="description",
            status=report_status,
            reporter_id=1,
            category_id=20,
        )

        report_repository.get_by_id.return_value = report

        if expected_exception:
            with pytest.raises(expected_exception):
                service.get_accessible_report(10, user)

            return

        result = service.get_accessible_report(10, user)

        assert result == report

    @pytest.mark.parametrize(
        ("category_id",),
        [
            (None,),
            ("not-a-number",),
        ],
    )
    def test_create_report_rejects_invalid_category_id(
        self,
        service,
        category_id,
    ):
        with pytest.raises(ValidationError):
            service.create_report(
                reporter=User(
                    id=1,
                    role=Role.CITIZEN,
                ),
                category_id=category_id,
                title="title",
                description="description",
                latitude="45.0703",
                longitude="7.6869",
                photos=[
                    Mock(
                        filename="photo.jpg",
                        content_type="image/jpeg",
                    ),
                ],
            )

    @pytest.mark.parametrize(
        (
            "title",
            "description",
            "latitude",
            "longitude",
            "photos",
            "expected_message",
        ),
        [
            (
                None,
                "description",
                "45.0703",
                "7.6869",
                [Mock(filename="photo.jpg")],
                "Title and description are required.",
            ),
            (
                "title",
                "",
                "45.0703",
                "7.6869",
                [Mock(filename="photo.jpg")],
                "Title and description are required.",
            ),
            (
                "title",
                "description",
                None,
                "7.6869",
                [Mock(filename="photo.jpg")],
                "Latitude and longitude are required.",
            ),
            (
                "title",
                "description",
                "45.0703",
                None,
                [Mock(filename="photo.jpg")],
                "Latitude and longitude are required.",
            ),
            (
                "title",
                "description",
                "north",
                "7.6869",
                [Mock(filename="photo.jpg")],
                "Latitude and longitude must be valid numbers.",
            ),
            (
                "title",
                "description",
                "45.0703",
                "7.6869",
                [],
                "At least one photo is required.",
            ),
        ],
    )
    def test_create_report_rejects_invalid_input(
        self,
        service,
        category_repository,
        title,
        description,
        latitude,
        longitude,
        photos,
        expected_message,
    ):
        category_repository.get_by_id.return_value = Category(
            id=20,
            name="Public Lighting",
            is_active=True,
        )

        with pytest.raises(ValidationError, match=expected_message):
            service.create_report(
                reporter=User(
                    id=1,
                    role=Role.CITIZEN,
                ),
                category_id=20,
                title=title,
                description=description,
                latitude=latitude,
                longitude=longitude,
                photos=photos,
            )

    @pytest.mark.parametrize(
        ("already_following",),
        [
            (False,),
            (True,),
        ],
    )
    def test_follow_report(
        self,
        service,
        report_repository,
        session_mock,
        already_following,
    ):
        report = Report(
            id=10,
            title="title",
            description="description",
            status=ReportStatus.RESOLVED,
        )

        reloaded_report = Report(
            id=10,
            title="title",
            description="description",
            status=ReportStatus.RESOLVED,
        )

        report_repository.get_by_id.side_effect = [
            report,
            reloaded_report,
        ]

        report_repository.get_follower.return_value = (
            ReportFollower(
                report_id=10,
                user_id=1,
            )
            if already_following
            else None
        )

        result = service.follow_report(
            10,
            User(
                id=1,
                role=Role.CITIZEN,
            ),
        )

        if already_following:
            report_repository.add_follower.assert_not_called()

            session_mock.commit.assert_not_called()

            assert result == report

            return

        report_repository.add_follower.assert_called_once()

        session_mock.commit.assert_called_once_with()

        assert result == reloaded_report

    @pytest.mark.parametrize(
        ("follower_exists",),
        [
            (True,),
            (False,),
        ],
    )
    def test_unfollow_report(
        self,
        service,
        report_repository,
        session_mock,
        follower_exists,
    ):
        report = Report(
            id=10,
            title="title",
            description="description",
            status=ReportStatus.RESOLVED,
        )

        reloaded_report = Report(
            id=10,
            title="title",
            description="description",
            status=ReportStatus.RESOLVED,
        )

        follower = (
            ReportFollower(
                report_id=10,
                user_id=1,
            )
            if follower_exists
            else None
        )

        report_repository.get_by_id.side_effect = [
            report,
            reloaded_report,
        ]

        report_repository.get_follower.return_value = follower

        result = service.unfollow_report(
            10,
            User(
                id=1,
                role=Role.CITIZEN,
            ),
        )

        if follower_exists:
            report_repository.remove_follower.assert_called_once_with(
                follower,
            )

            session_mock.commit.assert_called_once_with()
        else:
            report_repository.remove_follower.assert_not_called()

            session_mock.commit.assert_not_called()

        assert result == reloaded_report