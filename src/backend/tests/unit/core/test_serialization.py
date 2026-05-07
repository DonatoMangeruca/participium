from __future__ import annotations

from datetime import datetime
from unittest.mock import Mock

import pytest

from participium.core.serialization import (
    _media_url,
    _serialize_party,
    _serialize_reporter,
    serialize_category,
    serialize_user,
    serialize_message,
    serialize_notification,
    serialize_photo,
    serialize_report_summary,
    serialize_report_detail,
)
from participium.models.enums import Role, ReportStatus, NotificationType


@pytest.mark.parametrize(
    "file_path, expected_url",
    [
        (None, None),
        ("", None),
        ("test.jpg", "/static/uploads/test.jpg"),
        ("path/to/file.png", "/static/uploads/path/to/file.png"),
    ],
)
def test_media_url(file_path, expected_url):
    assert _media_url(file_path) == expected_url


def test_serialize_category():
    category = Mock()
    category.id = 1
    category.name = "Test Category"
    category.is_active = True
    category.created_at = datetime(2023, 1, 1, 12, 0, 0)

    result = serialize_category(category)

    assert result == {
        "id": 1,
        "name": "Test Category",
        "is_active": True,
        "created_at": "2023-01-01T12:00:00",
    }


def test_serialize_category_minimal():
    category = Mock()
    category.id = 2
    category.name = "Minimal"
    category.is_active = False
    category.created_at = None

    result = serialize_category(category)

    assert result["created_at"] is None


@pytest.mark.parametrize(
    "has_category, has_pic, has_date",
    [
        (True, True, True),
        (False, False, False),
    ],
)
def test_serialize_user(has_category, has_pic, has_date):
    user = Mock()
    user.id = 10
    user.username = "jdoe"
    user.first_name = "John"
    user.last_name = "Doe"
    user.email = "john@example.com"
    user.role = Role.CITIZEN
    user.category_id = 1 if has_category else None
    user.is_active = True
    user.is_email_verified = True
    user.email_notifications_enabled = True
    user.profile_picture_path = "pic.jpg" if has_pic else None
    user.created_at = datetime(2023, 5, 1) if has_date else None

    if has_category:
        user.category = Mock()
        user.category.id = 1
        user.category.name = "Cat1"
        user.category.is_active = True
        user.category.created_at = None
    else:
        user.category = None

    result = serialize_user(user)

    assert result["id"] == 10
    assert result["role"] == "citizen"
    if has_category:
        assert result["category"]["name"] == "Cat1"
    else:
        assert result["category"] is None

    if has_pic:
        assert result["profile_picture_url"] == "/static/uploads/pic.jpg"
    else:
        assert result["profile_picture_url"] is None


def test_serialize_notification():
    notif = Mock()
    notif.id = 100
    notif.type = NotificationType.MESSAGE
    notif.title = "New Message"
    notif.body = "You have a new message"
    notif.report_id = 50
    notif.is_read = False
    notif.created_at = datetime(2023, 6, 1, 10, 0)

    result = serialize_notification(notif)
    assert result["id"] == 100
    assert result["type"] == "message"
    assert result["created_at"] == "2023-06-01T10:00:00"


def test_serialize_party_none():
    assert _serialize_party(None) == {"id": None, "display_name": "Deleted User", "role": None}


@pytest.mark.parametrize(
    "first, last, username, expected_display",
    [
        ("Mario", "Rossi", "mrossi", "Mario Rossi"),
        ("", "", "justuser", "justuser"),
        ("OnlyFirst", "", "user1", "OnlyFirst"),
    ],
)
def test_serialize_party_user(first, last, username, expected_display):
    user = Mock()
    user.id = 5
    user.first_name = first
    user.last_name = last
    user.username = username
    user.role = Role.OPERATOR

    result = _serialize_party(user)
    assert result["id"] == 5
    assert result["display_name"] == expected_display
    assert result["role"] == "operator"

