from __future__ import annotations

import pytest
from participium.models.enums import NotificationType, Role
from participium.models.notification import Notification
from participium.models.report import Report
from participium.models.user import User
from participium.services.notification_service import NotificationService

from participium.models.enums import NotificationType


# Stub per NotificationService
class NotificationServiceStub(NotificationService):
    def create_notification(self, user: User | None, notification_type: NotificationType, title: str, body: str, report: Report | None = None, ) -> Notification | None:
        if user is None:
            return None
        return Notification(
            id=1,
            user_id=user.id if user else None,
            type=notification_type,
            title=title,
            body=body,
            report_id=report.id if report else None,
            report=report
        )

@pytest.fixture
# Quando avrò implementato il codice
def notification_service():
# Per ora uso uno stub
# return NotificationService()
    return NotificationServiceStub()


@pytest.fixture
def base_user():
    return User(
        id=1,
        username="testuser",
        first_name="Test",
        last_name="User",
        email="testuser@example.com",
        password_hash="hashedpassword",
        role=Role.CITIZEN,
        category_id=None,
        is_active=True,
        is_email_verified=True,
        email_notifications_enabled=True,
        profile_picture_path=None,
        category=None,
        reports=[],
        notifications=[],
        verification_tokens=[],
    )

@pytest.fixture
def base_report():
    return Report(
        id=42,
        title="Buca in strada",
    )

# Approccio analizzando i singoli test cases
# @pytest.mark.skip(reason="Function for creating notifications, not already implemented")
def test_notification_with_report(notification_service, base_user, base_report):
    result = notification_service.create_notification(
        user = base_user,
        notification_type = NotificationType.STATUS_CHANGE,
        title = "Aggiornamento Report",
        body = "Lo stato del tuo report è stato aggiornato.",
        report = base_report
    )
    assert result is not None
    assert isinstance(result, Notification)
    assert result.report is not None

# @pytest.mark.skip(reason="Function for creating notifications, not already implemented")
def test_notification_without_report(notification_service, base_user):
    result = notification_service.create_notification(
        user = base_user,
        notification_type = NotificationType.SYSTEM,
        title = "Annuncio Generale",
        body = "Questo è un annuncio generale senza report associato.",
        report = None
    )
    assert result is not None
    assert isinstance(result, Notification)
    assert result.report is None

# @pytest.mark.skip(reason="Function for creating notifications, not already implemented")
def test_notification_no_user(notification_service, base_report):
    result = notification_service.create_notification(
        user = None,
        notification_type = NotificationType.STATUS_CHANGE,
        title = "Notifica senza utente",
        body = "Questa notifica non ha un utente destinatario.",
        report = base_report
    )
    assert result is None

# @pytest.mark.skip(reason="Function for creating notifications, not yet implemented")
def test_notification_no_user_no_report(notification_service):
    result = notification_service.create_notification(
        user=None,
        notification_type=NotificationType.SYSTEM,
        title="Notifica senza utente",
        body="Questa notifica non ha un utente destinatario.",
        report=None,
    )
    assert result is None

def test_notification_no_exception_raised(notification_service, base_user, base_report):
    try:
        notification_service.create_notification(
            user=base_user,
            notification_type=NotificationType.STATUS_CHANGE,
            title="Titolo",
            body="Body",
            report=base_report,
        )
    except Exception as e:
        pytest.fail(f"create_notification ha sollevato un'eccezione inattesa: {e}")


# Vecchia implementazione (non avevamo ancora visto gli stub)
# Approccio analizzando i test cases in un unico test parametrizzato
# @pytest.mark.skip(reason="Function for creating notifications, not already implemented")
# @pytest.mark.parametrize("tc_id, has_user, has_report, expected_none, expected_has_report",
#     [
#         # CN-01 — valid user + report → Notification linked to report
#         ("CN-01", True,  True,  False, True),
#         # CN-02 — valid user, no report → Notification with no linked report
#         ("CN-02", True,  False, False, False),
#         # CN-03 — no user, report present → None
#         ("CN-03", False, True,  True,  False),
#         # CN-04 — no user, no report → None
#         ("CN-04", False, False, True,  False),
#     ],
#     ids=["CN-01", "CN-02", "CN-03", "CN-04"],
#     )
# def test_create_notification(
#     notification_service,
#     base_user,
#     base_report,
#     tc_id,
#     has_user,
#     has_report,
#     expected_none,
#     expected_has_report,
# ):
#     user = base_user if has_user else None
#     report = base_report if has_report else None
#     result = notification_service.create_notification(
#         user=user,
#         notification_type=NotificationType.STATUS_CHANGE,
#         title="Title",
#         body="Body",
#         report=report,
#     )
#     if expected_none:
#         assert result is None, tc_id
#     else:
#         assert result is not None, tc_id
#         assert isinstance(result, Notification), tc_id
#         if expected_has_report:
#             assert result.report is not None, tc_id
#         else:
#             assert result.report is None, tc_id











