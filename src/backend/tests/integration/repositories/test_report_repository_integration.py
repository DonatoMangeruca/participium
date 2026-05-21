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
from participium.models.enums import ReportStatus, Role
from participium.models.report import Report, ReportFollower, ReportPhoto, ReportStatusHistory
from participium.repositories.report_repository import ReportRepository


@pytest.mark.integration
class TestReportRepository(TestSession):
    @pytest.fixture(autouse=True)
    def setup_repository(self, setup_session):
        self.repository = ReportRepository(self.session)
        yield

    def create_base_report(self, status=ReportStatus.PENDING_APPROVAL, created_at=None, updated_at=None):
        user = create_user()
        category = create_category()

        self.session.add_all([user, category])
        self.session.commit()

        report = create_report(
            reporter_id=user.id,
            category_id=category.id,
            status=status,
            created_at=created_at,
            updated_at=updated_at,
        )

        self.session.add(report)
        self.session.commit()

        return report, user, category

    @pytest.mark.parametrize(
        ["status"],
        [
            [ReportStatus.PENDING_APPROVAL],
            [ReportStatus.RESOLVED],
        ],
    )
    def test_add(self, status):
        user = create_user()
        category = create_category()

        self.session.add_all([user, category])
        self.session.commit()

        report = create_report(
            reporter_id=user.id,
            category_id=category.id,
            status=status,
        )

        added_report = self.repository.add(report)
        self.session.commit()

        saved_report = self.session.get(Report, added_report.id)

        assert saved_report is not None
        assert saved_report.id == added_report.id
        assert saved_report.reporter_id == user.id
        assert saved_report.category_id == category.id
        assert saved_report.status == status

    def test_add_photo(self):
        report, _, _ = self.create_base_report()

        photo = create_report_photo(report.id)

        added_photo = self.repository.add_photo(photo)
        self.session.commit()

        saved_photo = self.session.get(ReportPhoto, added_photo.id)

        assert saved_photo is not None
        assert saved_photo.id == added_photo.id
        assert saved_photo.report_id == report.id

    def test_add_status_entry(self):
        report, user, _ = self.create_base_report()

        status_entry = create_status_entry(
            report_id=report.id,
            changed_by_id=user.id,
        )

        added_entry = self.repository.add_status_entry(status_entry)
        self.session.commit()

        saved_entry = self.session.get(ReportStatusHistory, added_entry.id)

        assert saved_entry is not None
        assert saved_entry.id == added_entry.id
        assert saved_entry.report_id == report.id
        assert saved_entry.changed_by_id == user.id

    def test_add_follower(self):
        report, _, _ = self.create_base_report()
        follower_user = create_user(
            username="follower",
            email="follower@mail.com",
        )

        self.session.add(follower_user)
        self.session.commit()

        follower = create_report_follower(
            report_id=report.id,
            user_id=follower_user.id,
        )

        added_follower = self.repository.add_follower(follower)
        self.session.commit()

        saved_follower = self.session.get(ReportFollower, added_follower.id)

        assert saved_follower is not None
        assert saved_follower.report_id == report.id
        assert saved_follower.user_id == follower_user.id

    @pytest.mark.parametrize(
        ["expected_result"],
        [
            [True],
            [False],
        ],
    )
    def test_get_follower(self, expected_result):
        report, _, _ = self.create_base_report()
        follower_user = create_user(
            username="follower",
            email="follower@mail.com",
        )

        self.session.add(follower_user)
        self.session.commit()

        follower = create_report_follower(report.id, follower_user.id)

        if expected_result:
            self.session.add(follower)
            self.session.commit()

        result = self.repository.get_follower(report.id, follower_user.id)

        if expected_result:
            assert result is not None
            assert result.report_id == report.id
            assert result.user_id == follower_user.id
        else:
            assert result is None

    def test_remove_follower(self):
        report, _, _ = self.create_base_report()
        follower_user = create_user(
            username="follower",
            email="follower@mail.com",
        )

        self.session.add(follower_user)
        self.session.commit()

        follower = create_report_follower(report.id, follower_user.id)
        self.session.add(follower)
        self.session.commit()

        self.repository.remove_follower(follower)
        self.session.commit()

        removed_follower = self.session.get(ReportFollower, follower.id)

        assert removed_follower is None

    @pytest.mark.parametrize(
        ["expected_result"],
        [
            [True],
            [False],
        ],
    )
    def test_get_by_id(self, expected_result):
        report, _, _ = self.create_base_report()
        report_id = report.id if expected_result else report.id + 1

        result = self.repository.get_by_id(report_id)

        if expected_result:
            assert result is not None
            assert result.id == report.id
        else:
            assert result is None

    @pytest.mark.parametrize(
        ["public_only", "expected_statuses"],
        [
            [False, [ReportStatus.PENDING_APPROVAL, ReportStatus.RESOLVED]],
            [True, [ReportStatus.RESOLVED]],
        ],
    )
    def test_list_reports_public_only(self, public_only, expected_statuses):
        user = create_user()
        category = create_category()

        self.session.add_all([user, category])
        self.session.commit()

        pending_report = create_report(
            reporter_id=user.id,
            category_id=category.id,
            title="Pending report",
            status=ReportStatus.PENDING_APPROVAL,
            created_at=datetime(2026, 3, 1, 10, 0, 0),
        )
        resolved_report = create_report(
            reporter_id=user.id,
            category_id=category.id,
            title="Resolved report",
            status=ReportStatus.RESOLVED,
            created_at=datetime(2026, 2, 2, 10, 0, 0),
        )

        self.session.add_all([pending_report, resolved_report])
        self.session.commit()

        result = self.repository.list_reports(public_only=public_only)

        assert [report.status for report in result] == expected_statuses

    @pytest.mark.parametrize(
        ["sort", "expected_titles"],
        [
            ["asc", ["Old report", "New report"]],
            ["desc", ["New report", "Old report"]],
        ],
    )
    def test_list_reports_sort(self, sort, expected_titles):
        user = create_user()
        category = create_category()

        self.session.add_all([user, category])
        self.session.commit()

        old_report = create_report(
            reporter_id=user.id,
            category_id=category.id,
            title="Old report",
            created_at=datetime(2026, 3, 1, 10, 0, 0),
        )
        new_report = create_report(
            reporter_id=user.id,
            category_id=category.id,
            title="New report",
            created_at=datetime(2026, 3, 20, 10, 0, 0),
        )

        self.session.add_all([old_report, new_report])
        self.session.commit()

        result = self.repository.list_reports(sort=sort)

        assert [report.title for report in result] == expected_titles

    def test_list_reports_with_conditions(self):
        user = create_user()
        category = create_category("Waste")
        other_category = create_category("Public Lighting")

        self.session.add_all([user, category, other_category])
        self.session.commit()

        matching_report = create_report(
            reporter_id=user.id,
            category_id=category.id,
            title="Matching report",
            status=ReportStatus.RESOLVED,
            created_at=datetime(2026, 3, 10, 10, 0, 0),
        )

        wrong_category_report = create_report(
            reporter_id=user.id,
            category_id=other_category.id,
            title="Wrong category report",
            status=ReportStatus.RESOLVED,
            created_at=datetime(2026, 3, 10, 10, 0, 0),
        )

        wrong_status_report = create_report(
            reporter_id=user.id,
            category_id=category.id,
            title="Wrong status report",
            status=ReportStatus.PENDING_APPROVAL,
            created_at=datetime(2026, 3, 10, 10, 0, 0),
        )

        out_of_date_report = create_report(
            reporter_id=user.id,
            category_id=category.id,
            title="Out of date report",
            status=ReportStatus.RESOLVED,
            created_at=datetime(2026, 2, 1, 10, 0, 0),
        )

        self.session.add_all([
            matching_report,
            wrong_category_report,
            wrong_status_report,
            out_of_date_report,
        ])
        self.session.commit()

        result = self.repository.list_reports(
            category_id=category.id,
            status=ReportStatus.RESOLVED,
            date_from=datetime(2026, 3, 1, 0, 0, 0),
            date_to=datetime(2026, 3, 31, 23, 59, 59),
        )

        assert len(result) == 1
        assert result[0].id == matching_report.id

    def test_list_user_reports(self):
        user = create_user()
        other_user = create_user(
            username="other",
            email="other@mail.com",
        )
        category = create_category()

        self.session.add_all([user, other_user, category])
        self.session.commit()

        user_report = create_report(
            reporter_id=user.id,
            category_id=category.id,
            title="User report",
        )
        other_report = create_report(
            reporter_id=other_user.id,
            category_id=category.id,
            title="Other report",
        )

        self.session.add_all([user_report, other_report])
        self.session.commit()

        result = self.repository.list_user_reports(user.id)

        assert len(result) == 1
        assert result[0].id == user_report.id
        assert result[0].reporter_id == user.id

    def test_list_pending(self):
        user = create_user()
        category = create_category()

        self.session.add_all([user, category])
        self.session.commit()

        pending_report = create_report(
            reporter_id=user.id,
            category_id=category.id,
            title="Pending report",
            status=ReportStatus.PENDING_APPROVAL,
        )
        resolved_report = create_report(
            reporter_id=user.id,
            category_id=category.id,
            title="Resolved report",
            status=ReportStatus.RESOLVED,
        )

        self.session.add_all([pending_report, resolved_report])
        self.session.commit()

        result = self.repository.list_pending()

        assert len(result) == 1
        assert result[0].id == pending_report.id
        assert result[0].status == ReportStatus.PENDING_APPROVAL

    def test_list_pending_with_filters(self):
        user = create_user()
        category = create_category("Waste")
        other_category = create_category("Public Lighting")

        self.session.add_all([user, category, other_category])
        self.session.commit()

        matching_report = create_report(
            reporter_id=user.id,
            category_id=category.id,
            title="Matching pending report",
            status=ReportStatus.PENDING_APPROVAL,
            created_at=datetime(2026, 3, 10, 10, 0, 0),
        )

        wrong_category_report = create_report(
            reporter_id=user.id,
            category_id=other_category.id,
            title="Wrong category pending report",
            status=ReportStatus.PENDING_APPROVAL,
            created_at=datetime(2026, 3, 10, 10, 0, 0),
        )

        out_of_date_report = create_report(
            reporter_id=user.id,
            category_id=category.id,
            title="Out of date pending report",
            status=ReportStatus.PENDING_APPROVAL,
            created_at=datetime(2026, 2, 1, 10, 0, 0),
        )

        resolved_report = create_report(
            reporter_id=user.id,
            category_id=category.id,
            title="Resolved report",
            status=ReportStatus.RESOLVED,
            created_at=datetime(2026, 3, 10, 10, 0, 0),
        )

        self.session.add_all([
            matching_report,
            wrong_category_report,
            out_of_date_report,
            resolved_report,
        ])
        self.session.commit()

        result = self.repository.list_pending(
            category_id=category.id,
            date_from=datetime(2026, 3, 1, 0, 0, 0),
            date_to=datetime(2026, 3, 31, 23, 59, 59),
        )

        assert len(result) == 1
        assert result[0].id == matching_report.id

    def test_list_for_category(self):
        user = create_user()
        category = create_category("Waste")
        other_category = create_category("Public Lighting")

        self.session.add_all([user, category, other_category])
        self.session.commit()

        report = create_report(
            reporter_id=user.id,
            category_id=category.id,
            status=ReportStatus.RESOLVED,
        )
        other_report = create_report(
            reporter_id=user.id,
            category_id=other_category.id,
            status=ReportStatus.RESOLVED,
        )
        pending_report = create_report(
            reporter_id=user.id,
            category_id=category.id,
            status=ReportStatus.PENDING_APPROVAL,
        )

        self.session.add_all([report, other_report, pending_report])
        self.session.commit()

        result = self.repository.list_for_category(category.id)

        assert len(result) == 1
        assert result[0].id == report.id
        assert result[0].category_id == category.id
        assert result[0].status != ReportStatus.PENDING_APPROVAL

    @pytest.mark.parametrize(
        ["role", "category_filter_expected"],
        [
            [Role.OPERATOR, True],
            [Role.ADMIN, False],
        ],
    )
    def test_list_operator_reports(self, role, category_filter_expected):
        user = create_user()
        category = create_category("Waste")
        other_category = create_category("Public Lighting")

        self.session.add_all([user, category, other_category])
        self.session.commit()

        category_report = create_report(
            reporter_id=user.id,
            category_id=category.id,
            status=ReportStatus.RESOLVED,
        )
        other_category_report = create_report(
            reporter_id=user.id,
            category_id=other_category.id,
            status=ReportStatus.RESOLVED,
        )

        self.session.add_all([category_report, other_category_report])
        self.session.commit()

        result = self.repository.list_operator_reports(
            role=role,
            category_id=category.id,
        )

        if category_filter_expected:
            assert len(result) == 1
            assert result[0].category_id == category.id
        else:
            assert len(result) == 2

    def test_list_followers(self):
        report, _, _ = self.create_base_report()

        follower_user = create_user(
            username="follower",
            email="follower@mail.com",
        )
        other_user = create_user(
            username="other_follower",
            email="other_follower@mail.com",
        )

        self.session.add_all([follower_user, other_user])
        self.session.commit()

        follower = create_report_follower(report.id, follower_user.id)
        other_follower = create_report_follower(report.id, other_user.id)

        self.session.add_all([follower, other_follower])
        self.session.commit()

        result = self.repository.list_followers(report.id)

        assert len(result) == 2
        assert {follower.user_id for follower in result} == {
            follower_user.id,
            other_user.id,
        }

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