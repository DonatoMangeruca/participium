import pytest
from datetime import datetime
from unittest.mock import Mock

from participium.models.enums import ReportStatus, Role
from participium.models.report import (
    Report,
    ReportFollower,
    ReportPhoto,
    ReportStatusHistory,
)
from participium.repositories.report_repository import ReportRepository
from tests.unit.fixtures import session_mock


@pytest.mark.unit
class TestReportRepository:
    @pytest.fixture
    def report_repository(self, session_mock):
        return ReportRepository(session_mock)

    def test_add(self, report_repository, session_mock):
        report = Report(id=1)

        result = report_repository.add(report)

        session_mock.add.assert_called_once_with(report)
        assert result == report

    def test_add_photo(self, report_repository, session_mock):
        photo = ReportPhoto(id=1, report_id=1)

        result = report_repository.add_photo(photo)

        session_mock.add.assert_called_once_with(photo)
        assert result == photo

    def test_add_status_entry(self, report_repository, session_mock):
        status_entry = ReportStatusHistory(id=1, report_id=1)

        result = report_repository.add_status_entry(status_entry)

        session_mock.add.assert_called_once_with(status_entry)
        assert result == status_entry

    def test_add_follower(self, report_repository, session_mock):
        follower = ReportFollower(id=1, report_id=1)

        result = report_repository.add_follower(follower)

        session_mock.add.assert_called_once_with(follower)
        assert result == follower

    def test_get_follower(self, report_repository, session_mock):
        follower = ReportFollower(report_id=1, user_id=3)

        session_mock.scalar.return_value = follower

        result = report_repository.get_follower(
            report_id=1,
            user_id=3,
        )

        session_mock.scalar.assert_called_once()
        assert result == follower

    def test_remove_follower(self, report_repository, session_mock):
        follower = ReportFollower(report_id=2, user_id=3)

        report_repository.remove_follower(follower)

        session_mock.delete.assert_called_once_with(follower)

    def test_get_by_id(self, report_repository, session_mock):
        report = Report(id=2)

        session_mock.scalar.return_value = report

        result = report_repository.get_by_id(2)

        session_mock.scalar.assert_called_once()
        assert result == report

    def test_list_reports(self, report_repository, session_mock):
        reports = [
            Report(id=1),
            Report(id=2),
            Report(id=3),
        ]

        results = Mock()
        results.unique.return_value = reports

        session_mock.scalars.return_value = results

        result = report_repository.list_reports()

        session_mock.scalars.assert_called_once()
        results.unique.assert_called_once()

        assert result == reports

    def test_list_report_conditions(self, report_repository, session_mock):
        date_from = datetime(2026, 3, 1)
        date_to = datetime(2026, 3, 25)

        reports = [
            Report(
                id=1,
                category_id=2,
                status=ReportStatus.RESOLVED,
            ),
            Report(
                id=2,
                category_id=2,
                status=ReportStatus.ASSIGNED,
            ),
        ]

        results = Mock()
        results.unique.return_value = [reports[1]]

        session_mock.scalars.return_value = results

        result = report_repository.list_reports(
            public_only=True,
            category_id=2,
            status=ReportStatus.ASSIGNED,
            date_from=date_from,
            date_to=date_to,
            sort="asc",
        )

        session_mock.scalars.assert_called_once()
        results.unique.assert_called_once()

        assert result == [reports[1]]

    def test_list_user_reports(self, report_repository, session_mock):
        reports = [
            Report(id=1, reporter_id=1),
            Report(id=2, reporter_id=1),
        ]

        results = Mock()
        results.unique.return_value = reports

        session_mock.scalars.return_value = results

        result = report_repository.list_user_reports(1)

        session_mock.scalars.assert_called_once()
        results.unique.assert_called_once()

        assert result == reports

    def test_list_pending(self, report_repository, session_mock):
        reports = [
            Report(
                id=1,
                status=ReportStatus.PENDING_APPROVAL,
            ),
            Report(
                id=2,
                status=ReportStatus.PENDING_APPROVAL,
            ),
        ]

        results = Mock()
        results.unique.return_value = reports

        session_mock.scalars.return_value = results

        result = report_repository.list_pending()

        session_mock.scalars.assert_called_once()
        results.unique.assert_called_once()

        assert result == reports

    def test_list_pending_conditions(self, report_repository, session_mock):
        date_from = datetime(2026, 3, 1)
        date_to = datetime(2026, 3, 25)

        reports = [
            Report(
                id=1,
                category_id=2,
                status=ReportStatus.PENDING_APPROVAL,
            ),
        ]

        results = Mock()
        results.unique.return_value = reports

        session_mock.scalars.return_value = results

        result = report_repository.list_pending(
            category_id=2,
            date_from=date_from,
            date_to=date_to,
        )

        session_mock.scalars.assert_called_once()
        results.unique.assert_called_once()

        assert result == reports

    def test_list_for_category(self, report_repository, session_mock):
        reports = [
            Report(id=1, category_id=2),
            Report(id=1, category_id=3),
        ]

        results = Mock()
        results.unique.return_value = [reports[0]]

        session_mock.scalars.return_value = results

        result = report_repository.list_for_category(2)

        session_mock.scalars.assert_called_once()
        results.unique.assert_called_once()

        assert result == [reports[0]]

    def test_list_operator_reports_role_operator(
        self,
        report_repository,
    ):
        reports = [
            Report(id=1, category_id=1),
        ]

        report_repository.list_for_category = Mock(
            return_value=reports,
        )

        result = report_repository.list_operator_reports(
            role=Role.OPERATOR,
            category_id=1,
        )

        report_repository.list_for_category.assert_called_once_with(1)

        assert result == reports

    def test_list_operator_reports_role_admin(
        self,
        report_repository,
    ):
        reports = [
            Report(id=1, category_id=1),
            Report(id=2, category_id=2),
        ]

        report_repository.list_for_category = Mock(
            return_value=reports,
        )

        result = report_repository.list_operator_reports(
            role=Role.ADMIN,
            category_id=2,
        )

        report_repository.list_for_category.assert_called_once_with(None)

        assert result == reports

    def test_list_followers(self, report_repository, session_mock):
        followers = [
            ReportFollower(report_id=1, user_id=2),
            ReportFollower(report_id=1, user_id=3),
        ]

        session_mock.scalars.return_value = followers

        result = report_repository.list_followers(1)

        session_mock.scalars.assert_called_once()

        assert result == followers

    def test_list_all(self, report_repository):
        reports = [
            Report(id=1),
            Report(id=2),
        ]

        report_repository.list_reports = Mock(
            return_value=reports,
        )

        result = report_repository.list_all()

        report_repository.list_reports.assert_called_once_with(
            public_only=False,
        )

        assert result == reports