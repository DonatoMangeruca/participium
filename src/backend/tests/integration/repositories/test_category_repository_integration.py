from __future__ import annotations
import pytest
from tests.integration.fixtures import TestSession, create_category
from participium.models.category import Category
from participium.repositories.category_repository import CategoryRepository

@pytest.mark.integration
class TestCategoryRepository(TestSession):
    @pytest.fixture(autouse=True)
    def setup_repository(self, setup_session):
        self.repository = CategoryRepository(self.session)
        yield

    @pytest.mark.parametrize(
        ["name", "is_active"],
        [
            ["Waste", True],
            ["Public Lighting", False],
        ],
    )

    def test_add(self, name, is_active):
        category = create_category(name, is_active=is_active)

        added_category = self.repository.add(category)
        self.session.commit()

        saved_category = self.session.get(Category, added_category.id)

        assert saved_category is not None
        assert saved_category.id == added_category.id
        assert saved_category.name == name
        assert saved_category.is_active is is_active

    @pytest.mark.parametrize(
        ["category_name", "expected_result"],
        [
            ["Waste", True],
            ["Invalid Category", False],
        ],
    )
    def test_get_by_id(self, category_name, expected_result):
        category = create_category("Waste")
        self.session.add(category)
        self.session.commit()

        category_id = category.id if expected_result else 999

        result = self.repository.get_by_id(category_id)

        if expected_result:
            assert result is not None
            assert result.id == category.id
            assert result.name == category_name
            assert result.is_active is True
        else:
            assert result is None

    @pytest.mark.parametrize(
        ["name", "expected_result"],
        [
            ["Waste", True],
            ["Invalid Category", False],
        ],
    )
    def test_get_by_name(self, name, expected_result):
        category = create_category("Waste")
        self.session.add(category)
        self.session.commit()

        result = self.repository.get_by_name(name)

        if expected_result:
            assert result is not None
            assert result.id == category.id
            assert result.name == name
            assert result.is_active is True
        else:
            assert result is None

    @pytest.mark.parametrize(
        ["active_only", "expected_names"],
        [
            [False, ["Public Lighting", "Waste"]],
            [True, ["Waste"]],
        ],
    )
    def test_list_all(self, active_only, expected_names):
        active_category = create_category("Waste", is_active=True)
        inactive_category = create_category("Public Lighting", is_active=False)

        self.session.add_all([active_category, inactive_category])
        self.session.commit()

        result = self.repository.list_all(active_only=active_only)

        assert [category.name for category in result] == expected_names