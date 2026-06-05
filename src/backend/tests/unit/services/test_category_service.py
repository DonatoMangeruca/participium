import pytest
from types import SimpleNamespace
from unittest.mock import Mock

from tests.unit.fixtures import session_mock
from participium.core.exceptions import NotFoundError, ValidationError
from participium.models.category import Category
from participium.services.category_service import CategoryService

@pytest.mark.unit
class TestCategoryService:
	
	CATEGORY1 = Category(
		id=1,
		name="category_name1",
		is_active=False
	)
	CATEGORY2 = Category(
		id=2,
		name="category_name2",
		is_active=True
	)

	@pytest.fixture
	def category_repository(self):
		return Mock()

	@pytest.fixture
	def service(self, session_mock, category_repository):
		return CategoryService(session_mock, category_repository)

	@pytest.mark.parametrize(
		["categories", "active_only"],
		[
			[[CATEGORY1, CATEGORY2], True],
			[[CATEGORY1, CATEGORY2], False]
		]
	)
	def test_list_categories(
		self, category_repository, service,
		categories, active_only
	):
		category_repository.list_all.return_value = categories
		service.list_categories(active_only=active_only)
		category_repository.list_all.assert_called_once_with(active_only=active_only)

	@pytest.mark.parametrize(
		["category", "category_id", "expected_exception"],
		[
			[CATEGORY1, 1, None],
			[None, 1, NotFoundError]
		]
	)
	def test_get_category(
		self, service, category_repository,
		category, category_id, expected_exception
	):
		category_repository.get_by_id.return_value = category
		if expected_exception:
			with pytest.raises(expected_exception):
				service.get_category(category_id)
		else:
			result = service.get_category(category_id)
			assert result == category

	@pytest.mark.parametrize(
		["get_category_value", "name", "expected_exception"],
		[
			[None, "new_category_name", None],
			[None, "", ValidationError],
			[CATEGORY1, "category_name1", ValidationError],
		]
	)
	def test_create_category(
		self, service, category_repository,
		get_category_value, name, expected_exception 
	):
		category_repository.get_by_name.return_value = get_category_value
		category_repository.add.return_value = None

		if expected_exception:
			with pytest.raises(expected_exception):
				service.create_category(name)
		else:
			service.create_category(name)
			category_repository.get_by_name.assert_called_once_with(name.strip())
			category_repository.add.assert_called_once()

	@pytest.mark.implementation_bug(
		reason="Empty name does not raise ValidationError"
	)
	@pytest.mark.parametrize(
		["get_by_name_value", "category", "category_id", "name", "is_active", "expected_exception"],
		[
			[None, CATEGORY1, 1, "new_category_name", True, None],
			[CATEGORY2, CATEGORY1, 1, "category_name2", True, ValidationError],
			[CATEGORY1, CATEGORY1, 1, "category_name1", True, None],
			[None, CATEGORY1, 1, "", True, ValidationError]
		]
	)
	def test_update_category(
		self, service, category_repository,
		get_by_name_value, category, category_id, name, is_active, expected_exception
	):
		category_repository.get_by_id.return_value = category
		category_repository.get_by_name.return_value = get_by_name_value
		if expected_exception:
			with pytest.raises(expected_exception):
				service.update_category(category_id, name=name, is_active=is_active)
		else:
			res = service.update_category(category_id, name=name, is_active=is_active)
			category_repository.get_by_id.assert_called_once_with(category_id)
			category_repository.get_by_name.assert_called_once_with(name.strip())
			assert res.name == name.strip()
			assert res.is_active == is_active