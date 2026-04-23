from __future__ import annotations

import pytest
from datetime import datetime
from participium.core.utils import parse_date

VALID_DATE_VALUE = "01-01-2015"
VALID_DATE = datetime.fromisoformat(VALID_DATE_VALUE)
INVALID_DATE_VALUE = "invalid_date_value"


@pytest.mark.skip("Disabled.")
@pytest.mark.parametrize(
    ("value", "expected"),
    (
        (VALID_DATE_VALUE, VALID_DATE),
        (None, None)
    )
)
def test_parse_date(value, expected):
    result = parse_date(value)
    assert result == expected

@pytest.mark.skip("Disabled.")
@pytest.mark.parametrize(
    ("value", "expected"),
    (
        (INVALID_DATE_VALUE)
    )
)
def test_parse_date_error(value):
    with pytest.raises(ValueError):
        parse_date(value)