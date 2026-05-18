from __future__ import annotations

import csv
import importlib.util
import io
from datetime import datetime, timedelta
from pathlib import Path

import pytest


def _load_utils_module():
	test_dir = Path(__file__).resolve().parent
	utils_path = test_dir.parent.parent / "participium" / "core" / "utils.py"
	spec = importlib.util.spec_from_file_location("participium.core.utils", utils_path)
	if spec is None or spec.loader is None:
		raise RuntimeError("Unable to load utils module for tests")
	module = importlib.util.module_from_spec(spec)
	spec.loader.exec_module(module)
	return module


_utils = _load_utils_module()
build_csv = _utils.build_csv
parse_date = _utils.parse_date
utcnow = _utils.utcnow


pytestmark = pytest.mark.unit


def test_utcnow_returns_recent_datetime() -> None:
	before = datetime.utcnow()
	value = utcnow()
	after = datetime.utcnow()

	assert isinstance(value, datetime)
	assert before <= value <= after
	assert value.tzinfo is None


@pytest.mark.parametrize("value", [None, ""])
def test_parse_date_returns_none_for_empty(value: str | None) -> None:
	assert parse_date(value) is None


def test_parse_date_parses_iso_string() -> None:
	value = "2024-05-07T14:30:45"
	result = parse_date(value)

	assert result == datetime(2024, 5, 7, 14, 30, 45)


def test_parse_date_raises_for_invalid_input() -> None:
	with pytest.raises(ValueError):
		parse_date("not-a-date")


def test_build_csv_writes_header_and_rows() -> None:
	rows = [
		{"id": 1, "name": "Alice"},
		{"id": 2, "name": "Bob"},
	]
	fieldnames = ["id", "name"]

	output = build_csv(rows, fieldnames)
	reader = csv.reader(io.StringIO(output))
	parsed = list(reader)

	assert parsed == [
		["id", "name"],
		["1", "Alice"],
		["2", "Bob"],
	]


def test_build_csv_with_no_rows_only_header() -> None:
	output = build_csv([], ["a", "b"])
	reader = csv.reader(io.StringIO(output))
	parsed = list(reader)

	assert parsed == [["a", "b"]]
