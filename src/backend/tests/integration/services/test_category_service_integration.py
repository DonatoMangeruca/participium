import pytest
from participium.repositories.category_repository import CategoryRepository
from participium.services.category_service import CategoryService
from participium.models.category import Category
from participium.core.exceptions import NotFoundError, ValidationError
from tests.integration.fixtures import session, TestData

@pytest.mark.integration
class TestCategoryService:
    @pytest.fixture
    def category_repository(self, session):
        return CategoryRepository(session)
    @pytest.fixture
    def service(self, session, category_repository):
        return CategoryService(session, category_repository)

    TEST_INPUT_DATA = TestData({
        "category1": (Category, {
            "name": "category_name1",
            "is_active": True
        }),
        "category2": (Category, {
            "name": "category_name2",
            "is_active": True
        }),
        "category3": (Category, {
            "name": "category_name3",
            "is_active": False
        }),
        "category4": (Category, {
            "name": "category_name4",
            "is_active": False
        })
    })

    @pytest.mark.parametrize(
        ["input_data", "active_only", "expected_categories"],
        [
            [TEST_INPUT_DATA, False, ["category1", "category2", "category3", "category4"]],
            [TEST_INPUT_DATA, True, ["category1", "category2"]]
        ]
    )
    def test_list_categories(self, session, service, input_data, active_only, expected_categories):
        input_data.setup_and_commit(session)
        categories = [input_data.get_by_id(category) for category in expected_categories]
        retrieved = service.list_categories(active_only=active_only)
        assert len(retrieved) == len(categories)
        for category in retrieved:
            assert category in categories
    
    @pytest.mark.parametrize(
        ["input_data", "category_id", "expected_category"],
        [
            [TEST_INPUT_DATA, 1, "category1"],
            [TEST_INPUT_DATA, 2, "category2"],
            [TEST_INPUT_DATA, 5, None]
        ] 
    )
    def test_get_category(self, session, service, input_data, category_id, expected_category):
        input_data.setup_and_commit(session)
        category = input_data.get_by_id(expected_category)
        if category is None:
            with pytest.raises(NotFoundError):
                service.get_category(category_id)
        else:
            retrieved = service.get_category(category_id)
            assert retrieved.id == category.id
            assert retrieved.name == category.name
    
    @pytest.mark.parametrize(
        ["input_data", "name", "expected_exception"],
        [
            [None, "category_name", False],
            [None, "  category_name", False],
            [None, "category_name  ", False],
            [None, "", True],
            [TEST_INPUT_DATA, "category_name1", True],
            [TEST_INPUT_DATA, "  category_name1", True],
            [TEST_INPUT_DATA, "category_name1  ", True],
        ]
    )
    def test_create_category(self, session, service, input_data, name, expected_exception):
        if input_data: input_data.setup_and_commit(session)
        if expected_exception:
            with pytest.raises(ValidationError):
                service.create_category(name)
        else:
            created = service.create_category(name)
            assert created.name == name.strip()
    
    @pytest.mark.parametrize(
        ["input_data", "to_update", "name", "is_active", "expected_exception"],
        [
            [TEST_INPUT_DATA, "category1", "new_category_name", None, False],
            [TEST_INPUT_DATA, "category2", None, False, False],
            [TEST_INPUT_DATA, "category3", None, None, False],
            [TEST_INPUT_DATA, "category1", "", None, True],
            [TEST_INPUT_DATA, "category2", "category_name1", None, True]
        ]
    )
    def test_update_category(self, session, service, input_data, to_update, name, is_active, expected_exception):
        input_data.setup_and_commit(session)
        category = input_data.get_by_id(to_update)
        if expected_exception:
            with pytest.raises(ValidationError):
                service.update_category(category.id, name=name, is_active=is_active)
        else:
            updated = service.update_category(category.id, name=name, is_active=is_active)
            if name:
                assert name.strip()
