import pytest
from unittest.mock import Mock

from sqlalchemy.orm import Session

from participium.models.category import Category
from participium.repositories.category_repository import CategoryRepository
from tests.unit.fixtures import session_mock


@pytest.mark.unit
class TestCategoryRepository:
    @pytest.fixture
    def category_repository(self, session_mock):
        return CategoryRepository(session=session_mock)

    def test_add_category(self, category_repository, session_mock):
        category = Category(name="category_name1")

        result = category_repository.add(category)

        session_mock.add.assert_called_once_with(category)
        assert result == category

    def test_get_by_id(self, category_repository, session_mock):
        category = Category(id=1, name="category_name1")
        session_mock.get.return_value = category

        result = category_repository.get_by_id(1)

        session_mock.get.assert_called_once_with(Category, 1)
        assert result == category

    def test_get_by_name(self, category_repository, session_mock):
        category = Category(id=1, name="category_name1")
        session_mock.scalar.return_value = category

        result = category_repository.get_by_name("category_name1")

        session_mock.scalar.assert_called_once()
        assert result == category

    def test_list_all(self, category_repository, session_mock):
        categories = [
            Category(name="category_name1"),
            Category(name="category_name2"),
        ]

        session_mock.scalars.return_value = categories

        result = category_repository.list_all()

        session_mock.scalars.assert_called_once()
        assert result == categories

    def test_list_all_active_only(self, category_repository, session_mock):
        categories = [
            Category(name="category_name1", is_active=True),
            Category(name="Sewerage", is_active=False),
        ]

        session_mock.scalars.return_value = [categories[0]]

        result = category_repository.list_all(active_only=True)

        session_mock.scalars.assert_called_once()
        assert result == [categories[0]]