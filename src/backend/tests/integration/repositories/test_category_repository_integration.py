from __future__ import annotations
import pytest
from tests.integration.fixtures import session, TestData
from participium.models.category import Category
from participium.repositories.category_repository import CategoryRepository

@pytest.mark.integration
class TestCategoryRepository:
    @pytest.fixture
    def repository(self, session):
        return CategoryRepository(session)

    @pytest.mark.parametrize(
        ["category"],
        [
            [Category(name="category1", is_active=True)],
            [Category(name="category2", is_active=False)],
        ],
    )

    def test_add(self, session, repository, category):
        added_category = repository.add(category)
        session.commit()

        saved_category = session.get(Category, added_category.id)

        assert saved_category is not None
        assert saved_category.id == added_category.id
        assert saved_category.name == category.name
        assert saved_category.is_active == category.is_active

    TEST_INPUT_DATA = TestData({
                    "category1": (Category, {
                        "id": 1,
                        "name": "category_name1",
                        "is_active": True
                    }),
                    "category2": (Category, {
                        "id": 2,
                        "name": "category_name2",
                        "is_active": False
                    })
                })

    @pytest.mark.parametrize(
        ["category_id", "expected_category"],
        [
            [1, "category1"],
            [3, None]
        ],
    )
    def test_get_by_id(self, session, repository, category_id, expected_category):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        category = self.TEST_INPUT_DATA.get_by_id(expected_category)

        result = repository.get_by_id(category_id)

        if category:
            assert result is not None
            assert result.id == category.id
            assert result.name == category.name
            assert result.is_active == category.is_active
        else:
            assert result is None

    @pytest.mark.parametrize(
        ["name", "expected_category"],
        [
            ["category_name1", "category1"],
            ["invalid_category_name", None],
        ],
    )
    def test_get_by_name(self, session, repository, name, expected_category):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        category = self.TEST_INPUT_DATA.get_by_id(expected_category)

        result = repository.get_by_name(name)

        if category:
            assert result is not None
            assert result.id == category.id
            assert result.name == category.name
            assert result.is_active == category.is_active
        else:
            assert result is None

    @pytest.mark.parametrize(
        ["active_only", "expected_categories"],
        [
            [False, ["category1", "category2"]],
            [True, ["category1"]],
        ],
    )
    def test_list_all(self, session, repository, active_only, expected_categories):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        categories = [self.TEST_INPUT_DATA.get_by_id(category) for category in expected_categories]

        result = repository.list_all(active_only=active_only)

        assert len(result) == len(categories)
        for category in result:
            assert category in categories