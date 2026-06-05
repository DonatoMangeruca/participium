import pytest
from types import SimpleNamespace
from unittest.mock import Mock

from participium.controllers.operator_controller import OperatorController, OperatorDashboardContext
from participium.models.enums import Role


REPORT_ID = 10
OPERATOR_ID = 3
CATEGORY_ID = 20
NEXT_STATUS = "resolved"
NOTE = "Checked and fixed."


@pytest.fixture
def report_service():
	return Mock()


@pytest.fixture
def notification_service():
	return Mock()


@pytest.fixture
def controller(report_service, notification_service):
	return OperatorController(report_service=report_service, notification_service=notification_service)


def make_operator(operator_id=OPERATOR_ID, role=Role.OPERATOR, category_id=CATEGORY_ID):
	return SimpleNamespace(id=operator_id, role=role, category_id=category_id)


def make_report(report_id=REPORT_ID):
	return SimpleNamespace(id=report_id)

@pytest.mark.unit
def test_init_sets_services(report_service, notification_service):
	controller = OperatorController(report_service=report_service, notification_service=notification_service)

	assert controller.report_service == report_service
	assert controller.notification_service == notification_service

@pytest.mark.unit
def test_build_dashboard_for_admin_uses_filters_as_is(controller, report_service, notification_service):
	operator = make_operator(role=Role.ADMIN)
	filters = {"status": "pending"}
	pending_reports = [make_report()]
	assigned_reports = [make_report(11)]
	unread_counts = {REPORT_ID: 2}
	report_service.list_pending_reports.return_value = pending_reports
	report_service.list_operator_reports.return_value = assigned_reports
	notification_service.count_unread_message_notifications_by_report.return_value = unread_counts

	result = controller.build_dashboard(operator, filters)

	report_service.list_pending_reports.assert_called_once_with(filters)
	report_service.list_operator_reports.assert_called_once_with(operator)
	notification_service.count_unread_message_notifications_by_report.assert_called_once_with(operator.id)
	assert result == OperatorDashboardContext(
		pending_reports=pending_reports,
		assigned_reports=assigned_reports,
		unread_message_counts=unread_counts,
	)

@pytest.mark.unit
def test_build_dashboard_for_operator_adds_category_filter(
	controller, report_service, notification_service
):
	operator = make_operator(role=Role.OPERATOR, category_id=CATEGORY_ID)
	filters = {"status": "pending"}
	pending_reports = [make_report()]
	assigned_reports = [make_report(11)]
	unread_counts = {REPORT_ID: 1}
	report_service.list_pending_reports.return_value = pending_reports
	report_service.list_operator_reports.return_value = assigned_reports
	notification_service.count_unread_message_notifications_by_report.return_value = unread_counts

	result = controller.build_dashboard(operator, filters)

	report_service.list_pending_reports.assert_called_once_with({**filters, "category_id": CATEGORY_ID})
	report_service.list_operator_reports.assert_called_once_with(operator)
	notification_service.count_unread_message_notifications_by_report.assert_called_once_with(operator.id)
	assert result == OperatorDashboardContext(
		pending_reports=pending_reports,
		assigned_reports=assigned_reports,
		unread_message_counts=unread_counts,
	)

@pytest.mark.unit
def test_build_dashboard_with_no_filters_uses_empty_dict(
	controller, report_service, notification_service
):
	operator = make_operator(role=Role.ADMIN)
	pending_reports = [make_report()]
	assigned_reports = [make_report(11)]
	unread_counts = {REPORT_ID: 3}
	report_service.list_pending_reports.return_value = pending_reports
	report_service.list_operator_reports.return_value = assigned_reports
	notification_service.count_unread_message_notifications_by_report.return_value = unread_counts

	result = controller.build_dashboard(operator, filters=None)

	report_service.list_pending_reports.assert_called_once_with({})
	report_service.list_operator_reports.assert_called_once_with(operator)
	notification_service.count_unread_message_notifications_by_report.assert_called_once_with(operator.id)
	assert result == OperatorDashboardContext(
		pending_reports=pending_reports,
		assigned_reports=assigned_reports,
		unread_message_counts=unread_counts,
	)

@pytest.mark.unit
def test_build_dashboard_for_other_roles_returns_empty_pending_reports(
	controller, report_service, notification_service
):
	operator = make_operator(role=Role.CITIZEN)
	assigned_reports = [make_report(11)]
	unread_counts = {REPORT_ID: 5}
	report_service.list_operator_reports.return_value = assigned_reports
	notification_service.count_unread_message_notifications_by_report.return_value = unread_counts

	result = controller.build_dashboard(operator, filters={"status": "pending"})

	report_service.list_pending_reports.assert_not_called()
	report_service.list_operator_reports.assert_called_once_with(operator)
	notification_service.count_unread_message_notifications_by_report.assert_called_once_with(operator.id)
	assert result == OperatorDashboardContext(
		pending_reports=[],
		assigned_reports=assigned_reports,
		unread_message_counts=unread_counts,
	)

@pytest.mark.unit
def test_assign_report_delegates_to_report_service(controller, report_service):
	operator = make_operator()
	report = make_report()
	report_service.assign_report.return_value = report

	result = controller.assign_report(REPORT_ID, operator)

	report_service.assign_report.assert_called_once_with(REPORT_ID, operator)
	assert result == report


def test_update_status_delegates_to_report_service(controller, report_service):
	operator = make_operator()
	report = make_report()
	report_service.update_status.return_value = report

	result = controller.update_status(REPORT_ID, operator, NEXT_STATUS, note=NOTE)

	report_service.update_status.assert_called_once_with(REPORT_ID, operator, NEXT_STATUS, NOTE)
	assert result == report
