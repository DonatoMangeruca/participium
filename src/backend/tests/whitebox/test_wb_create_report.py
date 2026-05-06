from __future__ import annotations

import pytest

from participium.services.report_service import ReportService
from participium.models.report import Report
from participium.models.category import Category
from participium.models.user import User
from participium.repositories.category_repository import CategoryRepository
from participium.repositories.report_repository import ReportRepository
from participium.database.session import Session
from participium.services.storage_service import StorageService
from participium.services.notification_service import NotificationService
from participium.core.exceptions import *
from unittest.mock import Mock, patch
import datetime
from werkzeug.datastructures import FileStorage


pytestmark = pytest.mark.whitebox


# Structural tests for ReportService.create_report belong here.
# The current runnable smoke check is kept in test_wb_task06_smoke.py.

VALID_USER = User(
    username="user",
    email="user@test.com",
    first_name="first",
    last_name="last"
)

VALID_ID = 1
VALID_TITLE = "title"
VALID_DESCRIPTION = "description"
VALID_LATITUDE = 10.0
VALID_LONGITUDE = 10.0
VALID_FILENAME = "valid_file.jpg"
VALID_PHOTOS = [FileStorage(filename=VALID_FILENAME), FileStorage(filename=None), None]
VALID_SINGLE_PHOTOS = [FileStorage(filename=VALID_FILENAME)]
VALID_TWO_PHOTOS = [FileStorage(filename=VALID_FILENAME), FileStorage(filename=VALID_FILENAME)]
IS_ANONYMOUS = False

VALID_CATEGORY = Category(
    id=VALID_ID,
    name="valid_category",
    is_active=True
)
INVALID_CATEGORY = Category(
    id=VALID_ID,
    name="valid_category",
    is_active=False
)

INVALID_STR_CATEGORY_ID = "str_category_id"

INVALID_STR_LATITUDE = "str_latitude"
INVALID_STR_LONGITUDE = "str_longitude"

INVALID_PHOTOS = [FileStorage(filename=VALID_FILENAME), FileStorage(filename=VALID_FILENAME), FileStorage(filename=VALID_FILENAME), FileStorage(filename=VALID_FILENAME)]
INVALID_PHOTOS_WITH_ONE_NULL_FILENAME = [FileStorage(filename=None)]
INVALID_PHOTOS_WITH_TWO_NULL_FILENAME = [FileStorage(filename=None), FileStorage(filename=None)]

@pytest.fixture(autouse=True, scope="function")
def session():
    mocked = Mock(spec=Session)
    return mocked

@pytest.fixture(autouse=True, scope="function")
def report_repository():
    mocked = Mock(spec=ReportRepository)
    return mocked

@pytest.fixture
def category_repository():
    mocked = Mock(spec=CategoryRepository)
    return mocked

@pytest.fixture
def storage_service():
    mocked = Mock(spec=StorageService)
    return mocked

@pytest.fixture
def notification_service():
    mocked = Mock(spec=NotificationService)
    return mocked

@patch.object(ReportService, "get_report", lambda _, __: None)
@pytest.mark.parametrize(
    ["category", "category_id", "title", "description", "latitude", "longitude", "photos", "is_anonymous"],
    [
        [VALID_CATEGORY, VALID_ID, VALID_TITLE, VALID_DESCRIPTION, VALID_LATITUDE, VALID_LONGITUDE, VALID_PHOTOS, IS_ANONYMOUS],
        [VALID_CATEGORY, VALID_ID, VALID_TITLE, VALID_DESCRIPTION, VALID_LATITUDE, VALID_LONGITUDE, VALID_TWO_PHOTOS, IS_ANONYMOUS],
        [VALID_CATEGORY, VALID_ID, VALID_TITLE, VALID_DESCRIPTION, VALID_LATITUDE, VALID_LONGITUDE, VALID_SINGLE_PHOTOS, IS_ANONYMOUS],
    ]
)
def test_create_report_success(
        session, report_repository, category_repository,
        storage_service, notification_service,
        category,
        category_id,
        title,
        description,
        latitude,
        longitude,
        photos,
        is_anonymous
):
    category_repository.get_by_id = lambda id: category if category is not None and category.id == id else None
    
    service = ReportService(
        session=session,
        report_repository=report_repository,
        category_repository=category_repository,
        storage_service=storage_service,
        notification_service=notification_service
    )

    service.create_report(
        reporter=VALID_USER,
        category_id=category_id,
        title=title,
        description=description,
        latitude=latitude,
        longitude=longitude,
        photos=photos,
        is_anonymous=is_anonymous
    )

    report_repository.add.assert_called_once()
    report_repository.add_status_entry.assert_called_once()

@patch.object(ReportService, "get_report", lambda _, __: None)
@pytest.mark.parametrize(
    ["category", "category_id", "title", "description", "latitude", "longitude", "photos", "is_anonymous", "expected_exception"],
    [
        [VALID_CATEGORY, INVALID_STR_CATEGORY_ID, VALID_TITLE, VALID_DESCRIPTION, VALID_LATITUDE, VALID_LONGITUDE, VALID_PHOTOS, IS_ANONYMOUS, ValidationError],
        [None, None, VALID_TITLE, VALID_DESCRIPTION, VALID_LATITUDE, VALID_LONGITUDE, VALID_PHOTOS, IS_ANONYMOUS, ValidationError],
        [None, VALID_ID, VALID_TITLE, VALID_DESCRIPTION, VALID_LATITUDE, VALID_LONGITUDE, VALID_PHOTOS, IS_ANONYMOUS, ValidationError],
        [VALID_CATEGORY, VALID_ID, None, None, VALID_LATITUDE, VALID_LONGITUDE, VALID_PHOTOS, IS_ANONYMOUS, ValidationError],
        [VALID_CATEGORY, VALID_ID, VALID_TITLE, VALID_DESCRIPTION, None, None, VALID_PHOTOS, IS_ANONYMOUS, ValidationError],
        [VALID_CATEGORY, VALID_ID, VALID_TITLE, VALID_DESCRIPTION, INVALID_STR_LATITUDE, INVALID_STR_LONGITUDE, VALID_PHOTOS, IS_ANONYMOUS, ValidationError],
        [VALID_CATEGORY, VALID_ID, VALID_TITLE, VALID_DESCRIPTION, VALID_LATITUDE, VALID_LONGITUDE, [], IS_ANONYMOUS, ValidationError],
        [VALID_CATEGORY, VALID_ID, VALID_TITLE, VALID_DESCRIPTION, VALID_LATITUDE, VALID_LONGITUDE, INVALID_PHOTOS, IS_ANONYMOUS, ValidationError],
        [INVALID_CATEGORY, VALID_ID, VALID_TITLE, VALID_DESCRIPTION, VALID_LATITUDE, VALID_LONGITUDE, VALID_PHOTOS, IS_ANONYMOUS, ValidationError],
        [VALID_CATEGORY, VALID_ID, VALID_TITLE, None, VALID_LATITUDE, VALID_LONGITUDE, VALID_PHOTOS, IS_ANONYMOUS, ValidationError],
        [VALID_CATEGORY, VALID_ID, VALID_TITLE, VALID_DESCRIPTION, VALID_LATITUDE, None, VALID_PHOTOS, IS_ANONYMOUS, ValidationError],
        [VALID_CATEGORY, VALID_ID, VALID_TITLE, VALID_DESCRIPTION, VALID_LATITUDE, INVALID_STR_LONGITUDE, VALID_PHOTOS, IS_ANONYMOUS, ValidationError],
        [VALID_CATEGORY, VALID_ID, VALID_TITLE, VALID_DESCRIPTION, VALID_LATITUDE, VALID_LONGITUDE, INVALID_PHOTOS_WITH_ONE_NULL_FILENAME, IS_ANONYMOUS, ValidationError],
        [VALID_CATEGORY, VALID_ID, VALID_TITLE, VALID_DESCRIPTION, VALID_LATITUDE, VALID_LONGITUDE, INVALID_PHOTOS_WITH_TWO_NULL_FILENAME, IS_ANONYMOUS, ValidationError],
    ]
)
def test_create_report_error(
        session, report_repository, category_repository,
        storage_service, notification_service,
        category,
        category_id,
        title,
        description,
        latitude,
        longitude,
        photos,
        is_anonymous,
        expected_exception
):
    category_repository.get_by_id = lambda id: category if category is not None and category.id == id else None
    
    service = ReportService(
        session=session,
        report_repository=report_repository,
        category_repository=category_repository,
        storage_service=storage_service,
        notification_service=notification_service
    )

    with pytest.raises(expected_exception=expected_exception):
        service.create_report(
            reporter=VALID_USER,
            category_id=category_id,
            title=title,
            description=description,
            latitude=latitude,
            longitude=longitude,
            photos=photos,
            is_anonymous=is_anonymous
        )