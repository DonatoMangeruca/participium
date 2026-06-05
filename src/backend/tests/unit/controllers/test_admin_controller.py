import pytest
from types import SimpleNamespace
from unittest.mock import Mock

from participium.controllers.admin_controller import AdminController


CATEGORY_ID = 12
USER_ID = 5


@pytest.fixture
def category_service():
	return Mock()


@pytest.fixture
def user_service():
	return Mock()


@pytest.fixture
def statistics_service():
	return Mock()


@pytest.fixture
def controller(category_service, user_service, statistics_service):
	return AdminController(
		category_service=category_service,
		user_service=user_service,
		statistics_service=statistics_service,
	)


def make_category(category_id=CATEGORY_ID):
	return SimpleNamespace(id=category_id)


def make_user(user_id=USER_ID):
	return SimpleNamespace(id=user_id)

@pytest.mark.unit
def test_init_sets_services(category_service, user_service, statistics_service):
	controller = AdminController(
		category_service=category_service,
		user_service=user_service,
		statistics_service=statistics_service,
	)

	assert controller.category_service == category_service
	assert controller.user_service == user_service
	assert controller.statistics_service == statistics_service

@pytest.mark.unit
def test_list_categories_delegates_to_category_service(controller, category_service):
	categories = [make_category()]
	category_service.list_categories.return_value = categories

	result = controller.list_categories(active_only=True)

	category_service.list_categories.assert_called_once_with(active_only=True)
	assert result == categories

@pytest.mark.unit
def test_list_categories_uses_default_flag(controller, category_service):
	categories = [make_category()]
	category_service.list_categories.return_value = categories

	result = controller.list_categories()

	category_service.list_categories.assert_called_once_with(active_only=False)
	assert result == categories

@pytest.mark.unit
def test_create_category_delegates_to_category_service(controller, category_service):
	category = make_category()
	category_service.create_category.return_value = category

	result = controller.create_category("Roads")

	category_service.create_category.assert_called_once_with("Roads")
	assert result == category

@pytest.mark.unit
def test_update_category_delegates_to_category_service(controller, category_service):
	payload = {"name": "Parks", "is_active": True}
	category = make_category()
	category_service.update_category.return_value = category

	result = controller.update_category(CATEGORY_ID, payload)

	category_service.update_category.assert_called_once_with(
		CATEGORY_ID,
		name="Parks",
		is_active=True,
	)
	assert result == category

@pytest.mark.unit
def test_update_category_allows_missing_payload_fields(controller, category_service):
	payload = {}
	category = make_category()
	category_service.update_category.return_value = category

	result = controller.update_category(CATEGORY_ID, payload)

	category_service.update_category.assert_called_once_with(
		CATEGORY_ID,
		name=None,
		is_active=None,
	)
	assert result == category

@pytest.mark.unit
def test_list_users_delegates_to_user_service(controller, user_service):
	users = [make_user()]
	user_service.list_users.return_value = users

	result = controller.list_users()

	user_service.list_users.assert_called_once_with()
	assert result == users

@pytest.mark.unit
def test_create_user_delegates_to_user_service(controller, user_service):
	payload = {"username": "alice"}
	user = make_user()
	user_service.create_user.return_value = user

	result = controller.create_user(payload)

	user_service.create_user.assert_called_once_with(payload)
	assert result == user

@pytest.mark.unit
def test_update_user_delegates_to_user_service(controller, user_service):
	payload = {"first_name": "Alice"}
	user = make_user()
	user_service.update_user.return_value = user

	result = controller.update_user(USER_ID, payload)

	user_service.update_user.assert_called_once_with(USER_ID, payload)
	assert result == user

@pytest.mark.unit
def test_admin_statistics_delegates_to_statistics_service(controller, statistics_service):
	statistics = {"reports_by_category": {"Roads": 1}}
	statistics_service.admin_statistics.return_value = statistics

	result = controller.admin_statistics()

	statistics_service.admin_statistics.assert_called_once_with()
	assert result == statistics
