from __future__ import annotations

from datetime import datetime
from unittest.mock import Mock

import pytest

from participium.core.serialization import (
    _media_url,
    _serialize_party,
    _serialize_reporter,
    serialize_category,
    serialize_message,
    serialize_notification,
    serialize_photo,
    serialize_report_detail,
    serialize_report_summary,
    serialize_user,
)
from participium.models.enums import NotificationType, ReportStatus, Role


@pytest.mark.unit
class TestSerialization:
    @pytest.mark.parametrize(
        "file_path, expected_url",
        [
            (None, None),
            ("", None),
            ("test.jpg", "/static/uploads/test.jpg"),
            ("path/to/file.png", "/static/uploads/path/to/file.png"),
        ],
    )
    def test_media_url(self, file_path, expected_url):
        assert _media_url(file_path) == expected_url

    def test_serialize_category(self):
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

    def test_serialize_category_minimal(self):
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
    def test_serialize_user(self, has_category, has_pic, has_date):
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

    def test_serialize_notification(self):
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

    def test_serialize_party_none(self):
        assert _serialize_party(None) == {
            "id": None,
            "display_name": "Deleted User",
            "role": None,
        }

    @pytest.mark.parametrize(
        "first, last, username, expected_display",
        [
            ("Mario", "Rossi", "mrossi", "Mario Rossi"),
            ("", "", "justuser", "justuser"),
            ("OnlyFirst", "", "user1", "OnlyFirst"),
        ],
    )
    def test_serialize_party_user(self, first, last, username, expected_display):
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

    def test_serialize_message(self):
        msg = Mock()
        msg.id = 1000
        msg.report_id = 10
        msg.body = "Hello"
        msg.sender = Mock(id=1, first_name="A", last_name="B", role=Role.ADMIN)
        msg.recipient = Mock(id=2, first_name="C", last_name="D", role=Role.CITIZEN)
        msg.created_at = datetime(2023, 7, 1)

        result = serialize_message(msg)

        assert result["id"] == 1000
        assert result["sender"]["display_name"] == "A B"
        assert result["recipient"]["display_name"] == "C D"

    def test_serialize_photo(self):
        photo = Mock()
        photo.id = 500
        photo.file_path = "photo.jpg"
        photo.original_filename = "orig.jpg"
        photo.content_type = "image/jpeg"

        result = serialize_photo(photo)

        assert result == {
            "id": 500,
            "file_path": "photo.jpg",
            "url": "/static/uploads/photo.jpg",
            "original_filename": "orig.jpg",
            "content_type": "image/jpeg",
        }

    @pytest.mark.parametrize(
        "is_anonymous, viewer_role, viewer_id, expected_identity, has_reporter",
        [
            (False, Role.CITIZEN, 999, "Real Name", True),
            (True, None, None, "Anonymous Citizen", True),
            (True, Role.ADMIN, 999, "Real Name", True),
            (True, Role.CITIZEN, 1, "Real Name", True),
            (True, Role.CITIZEN, 999, "Anonymous Citizen", True),
            (True, Role.OPERATOR, 888, "Real Name", True),
            (False, None, None, "Deleted Citizen", False),
        ],
    )
    def test_serialize_reporter_logic(
        self,
        is_anonymous,
        viewer_role,
        viewer_id,
        expected_identity,
        has_reporter,
    ):
        if has_reporter:
            reporter = Mock()
            reporter.id = 1
            reporter.first_name = "Real"
            reporter.last_name = "Name"
            reporter.username = "realname"
            reporter.role = Role.CITIZEN
        else:
            reporter = None

        report = Mock()
        report.reporter = reporter
        report.reporter_id = 1 if has_reporter else None
        report.is_anonymous = is_anonymous
        report.category_id = 10

        viewer = None
        if viewer_role:
            viewer = Mock()
            viewer.id = viewer_id
            viewer.role = viewer_role
            viewer.category_id = 10 if viewer_role == Role.OPERATOR else 20

        result = _serialize_reporter(report, viewer)

        assert result["display_name"] == expected_identity

    def test_serialize_report_summary(self):
        report = Mock()
        report.id = 1
        report.title = "Title"
        report.description = "Desc"
        report.category = Mock(id=1, name="Cat", is_active=True, created_at=None)
        report.status = ReportStatus.ASSIGNED
        report.rejection_reason = None
        report.is_anonymous = False
        report.reporter = Mock(
            id=2,
            first_name="R",
            last_name="P",
            role=Role.CITIZEN,
        )
        report.reporter_id = 2
        report.latitude = 1.0
        report.longitude = 2.0
        report.photos = []
        report.followers = [Mock(user_id=10)]
        report.created_at = None
        report.updated_at = None

        result = serialize_report_summary(report)

        assert result["id"] == 1
        assert result["is_public"] is True
        assert result["is_followed_by_current_user"] is False

        viewer = Mock(id=10)
        result = serialize_report_summary(report, viewer=viewer)

        assert result["is_followed_by_current_user"] is True

        viewer = Mock(id=11)
        result = serialize_report_summary(report, viewer=viewer)

        assert result["is_followed_by_current_user"] is False

    def test_serialize_report_detail(self):
        report = Mock()
        report.id = 1
        report.title = "Title"
        report.description = "Desc"
        report.category = Mock(id=1, name="Cat", is_active=True, created_at=None)
        report.status = ReportStatus.PENDING_APPROVAL
        report.rejection_reason = None
        report.is_anonymous = False
        report.reporter = Mock(
            id=2,
            first_name="R",
            last_name="P",
            role=Role.CITIZEN,
        )
        report.reporter_id = 2
        report.latitude = 1.0
        report.longitude = 2.0
        report.photos = []
        report.followers = []
        report.created_at = None
        report.updated_at = None

        h1 = Mock(id=1)
        h1.previous_status = None
        h1.new_status = ReportStatus.PENDING_APPROVAL
        h1.note = "Initial"
        h1.changed_by = None
        h1.created_at = datetime(2023, 1, 1)

        report.status_history = [h1]

        m1 = Mock(id=1, body="M1", created_at=datetime(2023, 1, 2))
        m1.report_id = 1
        m1.sender = report.reporter
        m1.recipient = None

        report.messages = [m1]

        result = serialize_report_detail(report, include_messages=False)

        assert "messages" not in result
        assert len(result["status_history"]) == 1
        assert result["is_public"] is False

        result = serialize_report_detail(report, include_messages=True)

        assert len(result["messages"]) == 1
        assert result["messages"][0]["body"] == "M1"