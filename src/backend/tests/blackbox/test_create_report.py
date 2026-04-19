from __future__ import annotations
from backend.participium.models.report import Report
import pytest

from participium.services.report_service import ReportService
from participium.core.exceptions import ValidationError
    
@pytest.mark.parametrize(
    "tc_id, title, description, is_anonymous, file_count",
    [
        ("CR1", "Buca", "Buca grande", False, 1),
        ("CR2", "Rifiuti", "Spazzatura", True, 3),
    ]
)
def test_create_report_success(
    self, tc_id, title, description, is_anonymous, file_count, 
    reporter, cat_active, file_factory
):
    photos = file_factory(file_count)
    
    report = self.service.create_report(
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

@pytest.mark.parametrize(
    "tc_id, override_kwargs, expected_file_count",
    [
        ("CR3",  {"category_id": None}, 1),
        ("CR4",  {"category_id": "abc"}, 1),
        ("CR5",  {"category_id": -1}, 1),  # -1 simula un ID sconosciuto
        ("CR6",  {"category_id": "INACTIVE_MOCK"}, 1), # Gestito dinamicamente sotto
        ("CR7",  {"title": None}, 1),
        ("CR8",  {"description": None}, 1),
        ("CR9",  {"latitude": None}, 1),
        ("CR10", {"latitude": "invalid"}, 1),
        ("CR11", {"longitude": None}, 1),
        ("CR12", {}, 0), # [] (0 files)
        ("CR13", {}, 4), # [f1, f2, f3, f4] (> 3 files)
    ]
)
def test_create_report_validation_errors(
    self, tc_id, override_kwargs, expected_file_count, 
    reporter, cat_active, cat_inactive, file_factory
):
    kwargs = {
        "reporter": reporter,
        "category_id": cat_active.id,
        "title": "Buca",
        "description": "Buca grande",
        "latitude": 45.0,
        "longitude": 9.0,
        "photos": file_factory(expected_file_count),
        "is_anonymous": False
    }
    if override_kwargs.get("category_id") == "INACTIVE_MOCK":
        override_kwargs["category_id"] = cat_inactive.id
    kwargs.update(override_kwargs)

    with pytest.raises(ValidationError):
        self.service.create_report(**kwargs)