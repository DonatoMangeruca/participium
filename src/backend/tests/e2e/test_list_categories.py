import pytest

from tests.e2e.fixtures import session, application, client
from tests.integration.fixtures import TestData
from participium.models import Category

TEST_LIST_CATEGORIES_DATA1 = TestData({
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
        "is_active": True
    })
})

TEST_LIST_CATEGORIES_DATA2 = TestData({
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
    })
})

@pytest.mark.parametrize(
    ["input_data", "expected_categories"],
    [
        [TEST_LIST_CATEGORIES_DATA1, ["category1", "category2", "category3"]],
        [TEST_LIST_CATEGORIES_DATA2, ["category1", "category2"]]
    ]
)
def test_list_categories(session, client, input_data, expected_categories):
    input_data.setup_and_commit(session)
    categories = [input_data.get_by_id(category) for category in expected_categories]
    res = client.get("api/v1/categories")

    assert res.status_code == 200

    retrieved_names = [category["name"] for category in res.get_json()]
    category_names = [category.name for category in categories]

    assert len(retrieved_names) == len(category_names)
    for category_name in retrieved_names:
        assert category_name in category_names