import pytest
from datetime import datetime
from types import SimpleNamespace
from unittest.mock import Mock

from participium.core.exceptions import AuthorizationError, NotFoundError, ValidationError
from participium.models.enums import ReportStatus, Role
from participium.services.report_service import ReportService


REPORT_ID = 10
USER_ID = 1
ADMIN_ID = 2
OPERATOR_ID = 3
OTHER_OPERATOR_ID = 4
CATEGORY_ID = 20
OTHER_CATEGORY_ID = 21

TITLE = "Broken street light"
DESCRIPTION = "The light is broken near the park."
LATITUDE = "45.0703"
LONGITUDE = "7.6869"
STORED_PATH = "reports/photo.jpg"


@pytest.fixture
def session():
    return Mock()


@pytest.fixture
def report_repository():
    return Mock()


@pytest.fixture
def category_repository():
    return Mock()


@pytest.fixture
def storage_service():
    return Mock()


@pytest.fixture
def notification_service():
    return Mock()


@pytest.fixture
def service(
    session,
    report_repository,
    category_repository,
    storage_service,
    notification_service,
):
    return ReportService(
        session=session,
        report_repository=report_repository,
        category_repository=category_repository,
        storage_service=storage_service,
        notification_service=notification_service,
    )


def make_user(user_id=USER_ID, role=Role.CITIZEN, category_id=None):
    return SimpleNamespace(id=user_id, role=role, category_id=category_id)


def make_category(category_id=CATEGORY_ID, name="Public Lighting", is_active=True):
    return SimpleNamespace(id=category_id, name=name, is_active=is_active)


def make_photo(filename="photo.jpg", content_type="image/jpeg"):
    return SimpleNamespace(filename=filename, content_type=content_type)


def make_report(
    report_id=REPORT_ID,
    status=ReportStatus.RESOLVED,
    reporter=None,
    reporter_id=USER_ID,
    category=None,
    category_id=CATEGORY_ID,
    followers=None,
):
    category = category or make_category(category_id=category_id)
    reporter = reporter if reporter is not None else make_user(reporter_id)
    return SimpleNamespace(
        id=report_id,
        title=TITLE,
        description=DESCRIPTION,
        latitude=45.0703,
        longitude=7.6869,
        status=status,
        rejection_reason=None,
        reporter=reporter,
        reporter_id=reporter_id,
        category=category,
        category_id=category_id,
        followers=followers or [],
        created_at=datetime(2026, 5, 14, 10, 0),
    )


def test_list_public_reports_delegates_to_repository(service, report_repository):
    date_from = datetime(2026, 5, 1)
    date_to = datetime(2026, 5, 31)
    reports = [make_report()]
    report_repository.list_reports.return_value = reports

    result = service.list_public_reports(
        category_id=CATEGORY_ID,
        status=ReportStatus.RESOLVED,
        date_from=date_from,
        date_to=date_to,
        sort="asc",
    )

    report_repository.list_reports.assert_called_once_with(
        public_only=True,
        category_id=CATEGORY_ID,
        status=ReportStatus.RESOLVED,
        date_from=date_from,
        date_to=date_to,
        sort="asc",
    )
    assert result == reports


def test_list_user_reports_delegates_to_repository(service, report_repository):
    user = make_user()
    reports = [make_report()]
    report_repository.list_user_reports.return_value = reports

    result = service.list_user_reports(user)

    report_repository.list_user_reports.assert_called_once_with(USER_ID)
    assert result == reports


def test_get_report_returns_existing_report(service, report_repository):
    report = make_report()
    report_repository.get_by_id.return_value = report

    result = service.get_report(REPORT_ID)

    report_repository.get_by_id.assert_called_once_with(REPORT_ID)
    assert result == report


def test_get_report_raises_not_found_when_missing(service, report_repository):
    report_repository.get_by_id.return_value = None

    with pytest.raises(NotFoundError):
        service.get_report(REPORT_ID)


def test_get_accessible_report_returns_public_report(service, report_repository):
    report = make_report(status=ReportStatus.RESOLVED)
    report_repository.get_by_id.return_value = report

    result = service.get_accessible_report(REPORT_ID)

    assert result == report


def test_get_accessible_report_rejects_private_report_without_user(service, report_repository):
    report_repository.get_by_id.return_value = make_report(status=ReportStatus.PENDING_APPROVAL)

    with pytest.raises(AuthorizationError):
        service.get_accessible_report(REPORT_ID)


def test_get_accessible_report_allows_reporter_admin_and_category_operator(service, report_repository):
    private_report = make_report(status=ReportStatus.PENDING_APPROVAL)
    report_repository.get_by_id.return_value = private_report

    assert service.get_accessible_report(REPORT_ID, make_user(USER_ID)) == private_report
    assert service.get_accessible_report(REPORT_ID, make_user(ADMIN_ID, Role.ADMIN)) == private_report
    assert (
        service.get_accessible_report(REPORT_ID, make_user(OPERATOR_ID, Role.OPERATOR, CATEGORY_ID))
        == private_report
    )


def test_get_accessible_report_rejects_operator_from_another_category(service, report_repository):
    report_repository.get_by_id.return_value = make_report(status=ReportStatus.PENDING_APPROVAL)

    with pytest.raises(AuthorizationError):
        service.get_accessible_report(REPORT_ID, make_user(OTHER_OPERATOR_ID, Role.OPERATOR, OTHER_CATEGORY_ID))


def test_create_report_persists_report_photos_status_history_and_returns_reloaded_report(
    service,
    session,
    report_repository,
    category_repository,
    storage_service,
):
    reporter = make_user()
    category = make_category()
    photo = make_photo()
    reloaded_report = make_report(status=ReportStatus.PENDING_APPROVAL)
    category_repository.get_by_id.return_value = category
    storage_service.save.return_value = STORED_PATH
    report_repository.get_by_id.return_value = reloaded_report

    def add_report_side_effect(report):
        report.id = REPORT_ID

    report_repository.add.side_effect = add_report_side_effect

    result = service.create_report(
        reporter=reporter,
        category_id=str(CATEGORY_ID),
        title=f"  {TITLE}  ",
        description=f"  {DESCRIPTION}  ",
        latitude=LATITUDE,
        longitude=LONGITUDE,
        photos=[None, make_photo(filename=""), photo],
        is_anonymous=True,
    )

    category_repository.get_by_id.assert_called_once_with(CATEGORY_ID)
    report_repository.add.assert_called_once()
    created_report = report_repository.add.call_args.args[0]
    assert created_report.title == TITLE
    assert created_report.description == DESCRIPTION
    assert created_report.latitude == 45.0703
    assert created_report.longitude == 7.6869
    assert created_report.is_anonymous is True
    assert created_report.status == ReportStatus.PENDING_APPROVAL
    assert created_report.reporter_id == USER_ID
    assert created_report.category_id == CATEGORY_ID

    session.flush.assert_called_once_with()
    storage_service.save.assert_called_once_with(photo)
    report_repository.add_photo.assert_called_once()
    added_photo = report_repository.add_photo.call_args.args[0]
    assert added_photo.report_id == REPORT_ID
    assert added_photo.file_path == STORED_PATH
    assert added_photo.original_filename == "photo.jpg"
    assert added_photo.content_type == "image/jpeg"

    report_repository.add_status_entry.assert_called_once()
    status_entry = report_repository.add_status_entry.call_args.args[0]
    assert status_entry.report_id == REPORT_ID
    assert status_entry.previous_status is None
    assert status_entry.new_status == ReportStatus.PENDING_APPROVAL
    assert status_entry.changed_by_id == USER_ID

    session.commit.assert_called_once_with()
    report_repository.get_by_id.assert_called_once_with(REPORT_ID)
    assert result == reloaded_report


@pytest.mark.parametrize(
    "category_id",
    [None, "not-a-number"],
)
def test_create_report_rejects_missing_or_invalid_category_id(service, category_id):
    with pytest.raises(ValidationError):
        service.create_report(
            reporter=make_user(),
            category_id=category_id,
            title=TITLE,
            description=DESCRIPTION,
            latitude=LATITUDE,
            longitude=LONGITUDE,
            photos=[make_photo()],
        )


def test_create_report_rejects_unknown_or_inactive_category(service, category_repository):
    category_repository.get_by_id.return_value = make_category(is_active=False)

    with pytest.raises(ValidationError):
        service.create_report(
            reporter=make_user(),
            category_id=CATEGORY_ID,
            title=TITLE,
            description=DESCRIPTION,
            latitude=LATITUDE,
            longitude=LONGITUDE,
            photos=[make_photo()],
        )


@pytest.mark.parametrize(
    ["title", "description", "latitude", "longitude", "photos", "expected_message"],
    [
        [None, DESCRIPTION, LATITUDE, LONGITUDE, [make_photo()], "Title and description are required."],
        [TITLE, "", LATITUDE, LONGITUDE, [make_photo()], "Title and description are required."],
        [TITLE, DESCRIPTION, None, LONGITUDE, [make_photo()], "Latitude and longitude are required."],
        [TITLE, DESCRIPTION, LATITUDE, None, [make_photo()], "Latitude and longitude are required."],
        [TITLE, DESCRIPTION, "north", LONGITUDE, [make_photo()], "Latitude and longitude must be valid numbers."],
        [TITLE, DESCRIPTION, LATITUDE, LONGITUDE, [], "At least one photo is required."],
        [TITLE, DESCRIPTION, LATITUDE, LONGITUDE, [make_photo(filename="")], "At least one photo is required."],
        [
            TITLE,
            DESCRIPTION,
            LATITUDE,
            LONGITUDE,
            [make_photo("1.jpg"), make_photo("2.jpg"), make_photo("3.jpg"), make_photo("4.jpg")],
            "A report can contain at most 3 photos.",
        ],
    ],
)
def test_create_report_rejects_invalid_input(
    service,
    category_repository,
    title,
    description,
    latitude,
    longitude,
    photos,
    expected_message,
):
    category_repository.get_by_id.return_value = make_category()

    with pytest.raises(ValidationError, match=expected_message):
        service.create_report(
            reporter=make_user(),
            category_id=CATEGORY_ID,
            title=title,
            description=description,
            latitude=latitude,
            longitude=longitude,
            photos=photos,
        )


def test_follow_report_adds_follower_for_public_report(service, report_repository, session):
    report = make_report(status=ReportStatus.RESOLVED)
    reloaded_report = make_report(status=ReportStatus.RESOLVED)
    report_repository.get_by_id.side_effect = [report, reloaded_report]
    report_repository.get_follower.return_value = None
    user = make_user()

    result = service.follow_report(REPORT_ID, user)

    report_repository.add_follower.assert_called_once()
    follower = report_repository.add_follower.call_args.args[0]
    assert follower.report_id == REPORT_ID
    assert follower.user_id == USER_ID
    session.commit.assert_called_once_with()
    assert result == reloaded_report


def test_follow_report_returns_report_when_user_already_follows(service, report_repository, session):
    report = make_report(status=ReportStatus.RESOLVED)
    report_repository.get_by_id.return_value = report
    report_repository.get_follower.return_value = object()

    result = service.follow_report(REPORT_ID, make_user())

    report_repository.add_follower.assert_not_called()
    session.commit.assert_not_called()
    assert result == report


def test_follow_report_rejects_private_report(service, report_repository):
    report_repository.get_by_id.return_value = make_report(status=ReportStatus.PENDING_APPROVAL)

    with pytest.raises(ValidationError):
        service.follow_report(REPORT_ID, make_user())


def test_unfollow_report_removes_existing_follower(service, report_repository, session):
    report = make_report()
    reloaded_report = make_report()
    follower = object()
    report_repository.get_by_id.side_effect = [report, reloaded_report]
    report_repository.get_follower.return_value = follower

    result = service.unfollow_report(REPORT_ID, make_user())

    report_repository.remove_follower.assert_called_once_with(follower)
    session.commit.assert_called_once_with()
    assert result == reloaded_report


def test_unfollow_report_without_follower_does_not_commit(service, report_repository, session):
    report = make_report()
    reloaded_report = make_report()
    report_repository.get_by_id.side_effect = [report, reloaded_report]
    report_repository.get_follower.return_value = None

    result = service.unfollow_report(REPORT_ID, make_user())

    report_repository.remove_follower.assert_not_called()
    session.commit.assert_not_called()
    assert result == reloaded_report


def test_list_pending_reports_delegates_filters_to_repository(service, report_repository):
    filters = {"category_id": CATEGORY_ID, "date_from": datetime(2026, 5, 1), "date_to": datetime(2026, 5, 31)}
    reports = [make_report(status=ReportStatus.PENDING_APPROVAL)]
    report_repository.list_pending.return_value = reports

    result = service.list_pending_reports(filters)

    report_repository.list_pending.assert_called_once_with(
        category_id=CATEGORY_ID,
        date_from=filters["date_from"],
        date_to=filters["date_to"],
    )
    assert result == reports


def test_list_operator_reports_delegates_role_and_category(service, report_repository):
    operator = make_user(OPERATOR_ID, Role.OPERATOR, CATEGORY_ID)
    reports = [make_report()]
    report_repository.list_operator_reports.return_value = reports

    result = service.list_operator_reports(operator)

    report_repository.list_operator_reports.assert_called_once_with(Role.OPERATOR, CATEGORY_ID)
    assert result == reports


def test_assign_report_updates_pending_report_and_notifies_recipients(
    service,
    report_repository,
    notification_service,
    session,
):
    reporter = make_user(USER_ID)
    follower_user = make_user(OTHER_OPERATOR_ID)
    report = make_report(
        status=ReportStatus.PENDING_APPROVAL,
        reporter=reporter,
        followers=[SimpleNamespace(user=follower_user)],
    )
    reloaded_report = make_report(status=ReportStatus.ASSIGNED)
    report_repository.get_by_id.side_effect = [report, reloaded_report]
    operator = make_user(OPERATOR_ID, Role.OPERATOR, CATEGORY_ID)

    result = service.assign_report(REPORT_ID, operator)

    assert report.status == ReportStatus.ASSIGNED
    report_repository.add_status_entry.assert_called_once()
    status_entry = report_repository.add_status_entry.call_args.args[0]
    assert status_entry.previous_status == ReportStatus.PENDING_APPROVAL
    assert status_entry.new_status == ReportStatus.ASSIGNED
    assert status_entry.changed_by_id == OPERATOR_ID
    notification_service.notify_status_change.assert_called_once_with(
        recipients=[reporter, follower_user],
        report=report,
        body="Report #10 has been assigned for handling in category 'Public Lighting'.",
    )
    session.commit.assert_called_once_with()
    assert result == reloaded_report


def test_assign_report_rejects_citizen_operator(service):
    with pytest.raises(AuthorizationError):
        service.assign_report(REPORT_ID, make_user(role=Role.CITIZEN))


def test_assign_report_rejects_non_pending_report(service, report_repository):
    report_repository.get_by_id.return_value = make_report(status=ReportStatus.RESOLVED)

    with pytest.raises(ValidationError):
        service.assign_report(REPORT_ID, make_user(OPERATOR_ID, Role.OPERATOR, CATEGORY_ID))


def test_update_status_updates_report_and_notifies_recipients(
    service,
    report_repository,
    notification_service,
    session,
):
    reporter = make_user(USER_ID)
    report = make_report(status=ReportStatus.ASSIGNED, reporter=reporter)
    reloaded_report = make_report(status=ReportStatus.IN_PROGRESS)
    report_repository.get_by_id.side_effect = [report, reloaded_report]
    operator = make_user(OPERATOR_ID, Role.OPERATOR, CATEGORY_ID)

    result = service.update_status(REPORT_ID, operator, ReportStatus.IN_PROGRESS.value, note="Started")

    assert report.status == ReportStatus.IN_PROGRESS
    assert report.rejection_reason is None
    report_repository.add_status_entry.assert_called_once()
    status_entry = report_repository.add_status_entry.call_args.args[0]
    assert status_entry.previous_status == ReportStatus.ASSIGNED
    assert status_entry.new_status == ReportStatus.IN_PROGRESS
    assert status_entry.note == "Started"
    notification_service.notify_status_change.assert_called_once_with(
        recipients=[reporter],
        report=report,
        body="Report #10 is now 'In Progress'.",
    )
    session.commit.assert_called_once_with()
    assert result == reloaded_report


def test_update_status_sets_rejection_reason_for_rejected_report(service, report_repository):
    report = make_report(status=ReportStatus.PENDING_APPROVAL)
    reloaded_report = make_report(status=ReportStatus.REJECTED)
    report_repository.get_by_id.side_effect = [report, reloaded_report]

    result = service.update_status(
        REPORT_ID,
        make_user(ADMIN_ID, Role.ADMIN),
        ReportStatus.REJECTED.value,
        note="Duplicate report",
    )

    assert report.status == ReportStatus.REJECTED
    assert report.rejection_reason == "Duplicate report"
    assert result == reloaded_report


def test_update_status_rejects_invalid_role(service):
    with pytest.raises(AuthorizationError):
        service.update_status(REPORT_ID, make_user(role=Role.CITIZEN), ReportStatus.RESOLVED.value)


def test_update_status_rejects_invalid_status_value(service, report_repository):
    report_repository.get_by_id.return_value = make_report(status=ReportStatus.ASSIGNED)

    with pytest.raises(ValidationError, match="Invalid report status."):
        service.update_status(REPORT_ID, make_user(OPERATOR_ID, Role.OPERATOR, CATEGORY_ID), "invalid")


def test_update_status_requires_note_for_rejection(service, report_repository):
    report_repository.get_by_id.return_value = make_report(status=ReportStatus.PENDING_APPROVAL)

    with pytest.raises(ValidationError, match="Rejection reason is required."):
        service.update_status(REPORT_ID, make_user(OPERATOR_ID, Role.OPERATOR, CATEGORY_ID), ReportStatus.REJECTED.value)


def test_update_status_rejects_invalid_transition(service, report_repository):
    report_repository.get_by_id.return_value = make_report(status=ReportStatus.RESOLVED)

    with pytest.raises(ValidationError):
        service.update_status(REPORT_ID, make_user(OPERATOR_ID, Role.OPERATOR, CATEGORY_ID), ReportStatus.ASSIGNED.value)


def test_export_rows_returns_public_report_rows(service, report_repository):
    report = make_report(status=ReportStatus.RESOLVED)
    report_repository.list_reports.return_value = [report]

    result = service.export_rows(sort="asc")

    assert result == [
        {
            "id": REPORT_ID,
            "title": TITLE,
            "category": "Public Lighting",
            "status": ReportStatus.RESOLVED.value,
            "created_at": "2026-05-14T10:00:00",
            "latitude": 45.0703,
            "longitude": 7.6869,
        }
    ]


def test_is_public_returns_true_only_for_public_statuses():
    assert ReportService.is_public(make_report(status=ReportStatus.RESOLVED)) is True
    assert ReportService.is_public(make_report(status=ReportStatus.PENDING_APPROVAL)) is False


def test_recipients_filters_null_reporter_and_followers():
    follower_user = make_user(OTHER_OPERATOR_ID)
    report = make_report(
        followers=[SimpleNamespace(user=follower_user), SimpleNamespace(user=None)],
    )
    report.reporter = None

    assert ReportService._recipients(report) == [follower_user]


def test_ensure_operator_category_access_rejects_non_operator_and_wrong_category():
    report = make_report(category_id=CATEGORY_ID)

    with pytest.raises(AuthorizationError):
        ReportService._ensure_operator_category_access(make_user(role=Role.CITIZEN), report)

    with pytest.raises(AuthorizationError):
        ReportService._ensure_operator_category_access(
            make_user(OPERATOR_ID, Role.OPERATOR, OTHER_CATEGORY_ID),
            report,
        )
