import pytest
from types import SimpleNamespace
from unittest.mock import Mock

from participium.core.exceptions import NotFoundError, ValidationError
from participium.models.category import Category
from participium.services.category_service import CategoryService


CATEGORY_ID = 5
CATEGORY_NAME = "Road maintenance"


@pytest.fixture
def session():
	return Mock()


@pytest.fixture
def category_repository():
	return Mock()


@pytest.fixture
def service(session, category_repository):
	return CategoryService(session, category_repository)


def make_category(category_id=CATEGORY_ID, name=CATEGORY_NAME, is_active=True):
	return SimpleNamespace(id=category_id, name=name, is_active=is_active)


def test_init_sets_dependencies(session, category_repository):
	service = CategoryService(session, category_repository)

	assert service.session == session
	assert service.category_repository == category_repository


def test_list_categories_delegates_to_repository(service, category_repository):
	categories = [make_category()]
	category_repository.list_all.return_value = categories

	result = service.list_categories(active_only=True)

	category_repository.list_all.assert_called_once_with(active_only=True)
	assert result == categories


def test_list_categories_uses_default_flag(service, category_repository):
	categories = [make_category()]
	category_repository.list_all.return_value = categories

	result = service.list_categories()

	category_repository.list_all.assert_called_once_with(active_only=False)
	assert result == categories


def test_get_category_returns_category(service, category_repository):
	category = make_category()
	category_repository.get_by_id.return_value = category

	result = service.get_category(CATEGORY_ID)

	category_repository.get_by_id.assert_called_once_with(CATEGORY_ID)
	assert result == category


def test_get_category_raises_when_missing(service, category_repository):
	category_repository.get_by_id.return_value = None

	with pytest.raises(NotFoundError):
		service.get_category(CATEGORY_ID)


def test_create_category_strips_name_and_commits(service, session, category_repository):
	category_repository.get_by_name.return_value = None
	category_repository.add.side_effect = lambda category: category

	result = service.create_category("  Roads  ")

	category_repository.get_by_name.assert_called_once_with("Roads")
	category_repository.add.assert_called_once()
	created = category_repository.add.call_args.args[0]
	assert isinstance(created, Category)
	assert created.name == "Roads"
	assert created.is_active is True
	session.commit.assert_called_once_with()
	assert result == created


def test_create_category_requires_name(service, category_repository, session):
	with pytest.raises(ValidationError):
		service.create_category("   ")

	category_repository.add.assert_not_called()
	session.commit.assert_not_called()


def test_create_category_rejects_duplicate_name(service, category_repository, session):
	category_repository.get_by_name.return_value = make_category()

	with pytest.raises(ValidationError):
		service.create_category(CATEGORY_NAME)

	category_repository.add.assert_not_called()
	session.commit.assert_not_called()


def test_update_category_updates_name_and_active(service, category_repository, session):
	category = make_category()
	category_repository.get_by_id.return_value = category
	category_repository.get_by_name.return_value = None

	result = service.update_category(CATEGORY_ID, name="  Lighting ", is_active=False)

	category_repository.get_by_id.assert_called_once_with(CATEGORY_ID)
	category_repository.get_by_name.assert_called_once_with("Lighting")
	session.commit.assert_called_once_with()
	assert result == category
	assert category.name == "Lighting"
	assert category.is_active is False


def test_update_category_rejects_duplicate_name(service, category_repository, session):
	category = make_category()
	duplicate = make_category(category_id=999)
	category_repository.get_by_id.return_value = category
	category_repository.get_by_name.return_value = duplicate

	with pytest.raises(ValidationError):
		service.update_category(CATEGORY_ID, name="Lighting")

	session.commit.assert_not_called()


def test_update_category_allows_updating_with_same_name(service, category_repository, session):
	category = make_category(category_id=CATEGORY_ID)
	category_repository.get_by_id.return_value = category
	category_repository.get_by_name.return_value = category

	result = service.update_category(CATEGORY_ID, name=CATEGORY_NAME)

	category_repository.get_by_id.assert_called_once_with(CATEGORY_ID)
	category_repository.get_by_name.assert_called_once_with(CATEGORY_NAME)
	session.commit.assert_called_once_with()
	assert result == category


def test_update_category_updates_only_active_flag(service, category_repository, session):
	category = make_category()
	category_repository.get_by_id.return_value = category

	result = service.update_category(CATEGORY_ID, is_active=False)

	category_repository.get_by_id.assert_called_once_with(CATEGORY_ID)
	category_repository.get_by_name.assert_not_called()
	session.commit.assert_called_once_with()
	assert result == category
	assert category.is_active is False


def test_update_category_without_fields_commits_and_returns(service, category_repository, session):
	category = make_category()
	category_repository.get_by_id.return_value = category

	result = service.update_category(CATEGORY_ID)

	category_repository.get_by_id.assert_called_once_with(CATEGORY_ID)
	category_repository.get_by_name.assert_not_called()
	session.commit.assert_called_once_with()
	assert result == category
