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
        ["active_only", "expected_categories"],
        [
            [False, ["category1", "category2", "category3", "category4"]],
            [True, ["category1", "category2"]]
        ]
    )
    def test_list_categories(self, session, service, active_only, expected_categories):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        categories = [self.TEST_INPUT_DATA.get_by_id(category) for category in expected_categories]
        retrieved = service.list_categories(active_only=active_only)
        assert len(retrieved) == len(categories)
        for category in retrieved:
            assert category in categories
    
    @pytest.mark.parametrize(
        ["category_id", "expected_category"],
        [
            [1, "category1"],
            [2, "category2"],
            [5, None]
        ] 
    )
    def test_get_category(self, session, service, category_id, expected_category):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        category = self.TEST_INPUT_DATA.get_by_id(expected_category)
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
    
    @pytest.mark.implementation_bug(
        reason="Name with whitespaces only should return ValidationError"
    )
    @pytest.mark.parametrize(
        ["to_update", "name", "is_active", "expected_exception"],
        [
            ["category1", "new_category_name", None, None],
            ["category2", None, False, None],
            ["category3", None, None, None],
            ["category1", "", None, None],
            ["category1", "  ", None, ValidationError],
            ["category2", "category_name1", None, ValidationError]
        ]
    )
    def test_update_category(self, session, service, to_update, name, is_active, expected_exception):
        self.TEST_INPUT_DATA.setup_and_commit(session)
        category = self.TEST_INPUT_DATA.get_by_id(to_update)
        if expected_exception:
            with pytest.raises(expected_exception):
                service.update_category(category.id, name=name, is_active=is_active)
        else:
            updated = service.update_category(category.id, name=name, is_active=is_active)
            if name:
                assert updated.name == name.strip()
            if is_active:
                assert updated.is_active == is_active
