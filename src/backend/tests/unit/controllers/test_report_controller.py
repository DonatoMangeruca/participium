import pytest
from datetime import datetime
from types import SimpleNamespace
from unittest.mock import Mock

from participium.controllers.report_controller import ReportController, ReportDetailContext
from participium.models.enums import ReportStatus, Role


REPORT_ID = 10
USER_ID = 1
CATEGORY_ID = 20

TITLE = "Broken street light"
DESCRIPTION = "The street light near the park is broken."
LATITUDE = "45.0703"
LONGITUDE = "7.6869"
MESSAGE_BODY = "Can you add more details?"


@pytest.fixture
def report_service():
    return Mock()


@pytest.fixture
def messaging_service():
    return Mock()


@pytest.fixture
def notification_service():
    return Mock()


@pytest.fixture
def controller(report_service, messaging_service, notification_service):
    return ReportController(
        report_service=report_service,
        messaging_service=messaging_service,
        notification_service=notification_service,
    )


def make_user(user_id=USER_ID, role=Role.CITIZEN):
    return SimpleNamespace(id=user_id, role=role)


def make_report(report_id=REPORT_ID):
    return SimpleNamespace(id=report_id)


def make_photo(filename="photo.jpg"):
    return SimpleNamespace(filename=filename)

@pytest.mark.unit
def test_list_public_reports_delegates_to_report_service(controller, report_service):
    date_from = datetime(2026, 5, 1)
    date_to = datetime(2026, 5, 31)
    reports = [make_report()]
    report_service.list_public_reports.return_value = reports

    result = controller.list_public_reports(
        category_id=CATEGORY_ID,
        status=ReportStatus.RESOLVED,
        date_from=date_from,
        date_to=date_to,
        sort="asc",
    )

    report_service.list_public_reports.assert_called_once_with(
        category_id=CATEGORY_ID,
        status=ReportStatus.RESOLVED,
        date_from=date_from,
        date_to=date_to,
        sort="asc",
    )
    assert result == reports

@pytest.mark.unit
def test_list_user_reports_delegates_to_report_service(controller, report_service):
    user = make_user()
    reports = [make_report()]
    report_service.list_user_reports.return_value = reports

    result = controller.list_user_reports(user)

    report_service.list_user_reports.assert_called_once_with(user)
    assert result == reports

@pytest.mark.unit
def test_build_detail_context_marks_message_notifications_when_user_can_access_thread(
    controller,
    report_service,
    messaging_service,
    notification_service,
):
    user = make_user()
    report = make_report()
    report_service.get_accessible_report.return_value = report
    messaging_service.can_access_thread.return_value = True

    result = controller.build_detail_context(REPORT_ID, user)

    report_service.get_accessible_report.assert_called_once_with(REPORT_ID, user)
    messaging_service.can_access_thread.assert_called_once_with(report, user)
    notification_service.mark_report_message_notifications_as_read.assert_called_once_with(USER_ID, REPORT_ID)
    assert result == ReportDetailContext(report=report, can_access_messages=True)

@pytest.mark.unit
def test_build_detail_context_does_not_mark_notifications_when_thread_is_not_accessible(
    controller,
    report_service,
    messaging_service,
    notification_service,
):
    user = make_user()
    report = make_report()
    report_service.get_accessible_report.return_value = report
    messaging_service.can_access_thread.return_value = False

    result = controller.build_detail_context(REPORT_ID, user)

    notification_service.mark_report_message_notifications_as_read.assert_not_called()
    assert result == ReportDetailContext(report=report, can_access_messages=False)

@pytest.mark.unit
def test_build_detail_context_does_not_mark_notifications_for_anonymous_user(
    controller,
    report_service,
    messaging_service,
    notification_service,
):
    report = make_report()
    report_service.get_accessible_report.return_value = report
    messaging_service.can_access_thread.return_value = True

    result = controller.build_detail_context(REPORT_ID, user=None)

    report_service.get_accessible_report.assert_called_once_with(REPORT_ID, None)
    messaging_service.can_access_thread.assert_called_once_with(report, None)
    notification_service.mark_report_message_notifications_as_read.assert_not_called()
    assert result == ReportDetailContext(report=report, can_access_messages=True)

@pytest.mark.unit
def test_create_report_delegates_to_report_service(controller, report_service):
    reporter = make_user()
    photos = [make_photo()]
    created_report = make_report()
    report_service.create_report.return_value = created_report

    result = controller.create_report(
        reporter=reporter,
        category_id=str(CATEGORY_ID),
        title=TITLE,
        description=DESCRIPTION,
        latitude=LATITUDE,
        longitude=LONGITUDE,
        photos=photos,
        is_anonymous=True,
    )

    report_service.create_report.assert_called_once_with(
        reporter=reporter,
        category_id=str(CATEGORY_ID),
        title=TITLE,
        description=DESCRIPTION,
        latitude=LATITUDE,
        longitude=LONGITUDE,
        photos=photos,
        is_anonymous=True,
    )
    assert result == created_report

@pytest.mark.unit
def test_follow_report_delegates_to_report_service(controller, report_service):
    user = make_user()
    report = make_report()
    report_service.follow_report.return_value = report

    result = controller.follow_report(REPORT_ID, user)

    report_service.follow_report.assert_called_once_with(REPORT_ID, user)
    assert result == report

@pytest.mark.unit
def test_unfollow_report_delegates_to_report_service(controller, report_service):
    user = make_user()
    report = make_report()
    report_service.unfollow_report.return_value = report

    result = controller.unfollow_report(REPORT_ID, user)

    report_service.unfollow_report.assert_called_once_with(REPORT_ID, user)
    assert result == report

@pytest.mark.unit
def test_export_rows_delegates_to_report_service(controller, report_service):
    date_from = datetime(2026, 5, 1)
    date_to = datetime(2026, 5, 31)
    rows = [{"id": REPORT_ID, "title": TITLE}]
    report_service.export_rows.return_value = rows

    result = controller.export_rows(
        category_id=CATEGORY_ID,
        status=ReportStatus.RESOLVED,
        date_from=date_from,
        date_to=date_to,
        sort="asc",
    )

    report_service.export_rows.assert_called_once_with(
        category_id=CATEGORY_ID,
        status=ReportStatus.RESOLVED,
        date_from=date_from,
        date_to=date_to,
        sort="asc",
    )
    assert result == rows

@pytest.mark.unit
def test_list_messages_delegates_to_messaging_service(controller, messaging_service):
    report = make_report()
    user = make_user()
    messages = [SimpleNamespace(id=1)]
    messaging_service.list_messages.return_value = messages

    result = controller.list_messages(report, user)

    messaging_service.list_messages.assert_called_once_with(report, user)
    assert result == messages

@pytest.mark.unit
def test_send_message_delegates_to_messaging_service(controller, messaging_service):
    report = make_report()
    sender = make_user()
    message = SimpleNamespace(id=1, body=MESSAGE_BODY)
    messaging_service.send_message.return_value = message

    result = controller.send_message(report, sender, MESSAGE_BODY)

    messaging_service.send_message.assert_called_once_with(report, sender, MESSAGE_BODY)
    assert result == message
