from __future__ import annotations

import io
from unittest.mock import Mock

import pytest
from werkzeug.datastructures import FileStorage

from participium.core.exceptions import ValidationError
from participium.models.category import Category
from participium.models.report import Report
from participium.models.user import User
from participium.services.report_service import ReportService


@pytest.fixture
def reporter():
    return User(
        id=10,
        username="reporter",
        first_name="Mario",
        last_name="Rossi",
        email="reporter@test.com",
        password_hash="HASHED",
        is_active=True,
        is_email_verified=True,
    )


@pytest.fixture
def cat_active():
    return Category(id=1, name="Roads", is_active=True)


@pytest.fixture
def cat_inactive():
    return Category(id=2, name="Lighting", is_active=False)


@pytest.fixture
def file_factory():
    def _factory(count: int):
        files = []
        for index in range(count):
            stream = io.BytesIO(b"test")
            files.append(FileStorage(stream=stream, filename=f"photo-{index}.jpg"))
        return files

    return _factory


@pytest.fixture
def report_service(cat_active, cat_inactive):
    session = Mock()
    report_repository = Mock()
    category_repository = Mock()
    storage_service = Mock()
    notification_service = Mock()

    stored = {"report": None}

    def add_report(report):
        report.id = 123
        stored["report"] = report
        return report

    report_repository.add.side_effect = add_report
    report_repository.get_by_id.side_effect = lambda report_id: stored["report"]
    category_repository.get_by_id.side_effect = lambda category_id: {
        cat_active.id: cat_active,
        cat_inactive.id: cat_inactive,
    }.get(category_id)
    storage_service.save.side_effect = lambda _file: "/tmp/fake.jpg"

    return ReportService(
        session=session,
        report_repository=report_repository,
        category_repository=category_repository,
        storage_service=storage_service,
        notification_service=notification_service,
    )
    
@pytest.mark.parametrize(
    "tc_id, title, description, is_anonymous, file_count",
    [
        ("CR1", "Pothole", "Large pothole", False, 1),
        ("CR2", "Waste", "Trash", True, 3),
    ]
)
def test_create_report_success(
    tc_id, title, description, is_anonymous, file_count,
    reporter, cat_active, file_factory, report_service
):
    photos = file_factory(file_count)
    
    report = report_service.create_report(
        reporter=reporter,
        category_id=cat_active.id,
        title=title,
        description=description,
        latitude=45.0,
        longitude=9.0,
        photos=photos,
        is_anonymous=is_anonymous
    )
    assert report is not None
    assert isinstance(report, Report)
    assert report.is_anonymous == is_anonymous
    report_service.report_repository.get_by_id.assert_called_once_with(123)
    report_service.report_repository.add.assert_called_once()

@pytest.mark.parametrize(
    "tc_id, override_kwargs, expected_file_count",
    [
        ("CR3",  {"category_id": None}, 1),
        ("CR4",  {"category_id": "abc"}, 1),
        ("CR5",  {"category_id": -1}, 1),  # -1 stays for an unknown ID
        ("CR6",  {"category_id": "INACTIVE_MOCK"}, 1),
        ("CR7",  {"title": None}, 1),
        ("CR8",  {"description": None}, 1),
        ("CR9",  {"latitude": None}, 1),
        ("CR10", {"latitude": "invalid"}, 1),
        ("CR11", {"longitude": None}, 1),
        ("CR14", {"longitude": "invalid"}, 1),
        ("CR12", {}, 0), # [] (0 files case)
        ("CR13", {}, 4), # [f1, f2, f3, f4] (> 3 files case)
    ]
)
def test_create_report_validation_errors(
    tc_id, override_kwargs, expected_file_count,
    reporter, cat_active, cat_inactive, file_factory, report_service
):
    kwargs = {
        "reporter": reporter,
        "category_id": cat_active.id,
        "title": "Pothole",
        "description": "Large pothole",
        "latitude": 45.0,
        "longitude": 9.0,
        "photos": file_factory(expected_file_count),
        "is_anonymous": False
    }
    if override_kwargs.get("category_id") == "INACTIVE_MOCK":
        override_kwargs["category_id"] = cat_inactive.id
    kwargs.update(override_kwargs)

    with pytest.raises(ValidationError):
        report_service.create_report(**kwargs)


@pytest.mark.parametrize(
    "tc_id, override_kwargs, expect_success",
    [
        # Boundary per description
        ("DEB1", {"description": ""}, False),
        ("DEB2", {"description": " "}, True),
        
        # Boundary per title
        ("TTB1", {"title": ""}, False),
        ("TTB2", {"title": " "}, True),
        
        # Boundary per latitude
        ("LATB1", {"latitude": ""}, False),
        ("LATB2", {"latitude": " "}, False),
        ("LATB3", {"latitude": "0"}, True),
        
        # Boundary per longitude
        ("LONB1", {"longitude": ""}, False),
        ("LONB2", {"longitude": " "}, False),
        ("LONB3", {"longitude": "0"}, True),
    ]
)
def test_create_report_boundaries(
    tc_id, override_kwargs, expect_success,
    reporter, cat_active, file_factory, report_service
):
    # Setup di base valido
    kwargs = {
        "reporter": reporter,
        "category_id": cat_active.id,
        "title": "Pothole",
        "description": "Large pothole",
        "latitude": 45.0,
        "longitude": 9.0,
        "photos": file_factory(1),
        "is_anonymous": False
    }
    
    kwargs.update(override_kwargs)

    if expect_success:
        report = report_service.create_report(**kwargs)
        assert report is not None
        report_service.report_repository.add.assert_called_once()
    else:
        with pytest.raises(ValidationError):
            report_service.create_report(**kwargs)