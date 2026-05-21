from __future__ import annotations

from unittest.mock import Mock

import pytest

from participium.models.enums import Role
from participium.models.message import Message
from participium.models.report import Report, ReportStatusHistory
from participium.models.user import User
from participium.services.messaging_service import MessagingService


pytestmark = pytest.mark.whitebox


@pytest.fixture
def messaging_service_bundle() -> dict[str, object]:
    session = Mock()
    report_repository = Mock()
    message_repository = Mock()
    notification_service = Mock()
    service = MessagingService(
        session=session,
        report_repository=report_repository,
        message_repository=message_repository,
        notification_service=notification_service,
    )
    return {
        "service": service,
        "message_repository": message_repository,
    }


def test_resolve_recipient_t1_sender_is_admin(messaging_service_bundle: dict[str, object]) -> None:
    """
    T1: sender.role = ADMIN
    Esito Finale: report.reporter
    """
    service = messaging_service_bundle["service"]

    reporter = User(id=1, username="reporter", role=Role.CITIZEN)
    sender = User(id=2, username="admin_sender", role=Role.ADMIN)
    report = Report(id=10, reporter=reporter)

    recipient = service._resolve_recipient(report, sender)

    assert recipient == reporter


def test_resolve_recipient_t2_sender_is_user_messages_found(
    messaging_service_bundle: dict[str, object],
) -> None:
    """
    T2: sender.role = USER (CITIZEN), messages = [msg(OPERATOR), msg(USER)]
    Esito Finale: message.sender (the OPERATOR)
    Note: Reversed iteration means it checks the last message first.
    If messages are [msg(OPERATOR), msg(USER)], reversed is [msg(USER), msg(OPERATOR)].
    """
    service = messaging_service_bundle["service"]
    message_repo = messaging_service_bundle["message_repository"]

    sender = User(id=2, username="citizen_sender", role=Role.CITIZEN)
    operator = User(id=3, username="operator", role=Role.OPERATOR)
    citizen_other = User(id=4, username="citizen_other", role=Role.CITIZEN)

    msg_op = Message(id=101, sender=operator)
    msg_cit = Message(id=102, sender=citizen_other)

    # messages = [msg(OPERATOR), msg(USER)]
    message_repo.list_for_report.return_value = [msg_op, msg_cit]

    report = Report(id=10)
    report.status_history = []

    recipient = service._resolve_recipient(report, sender)

    # It should skip msg_cit (USER) and return operator (OPERATOR)
    assert recipient == operator


def test_resolve_recipient_t3_sender_is_user_no_messages_status_history_found(
    messaging_service_bundle: dict[str, object],
) -> None:
    """
    T3: sender.role = USER, messages = [], status_history = [event(ADMIN)]
    Esito Finale: status_event.changed_by
    """
    service = messaging_service_bundle["service"]
    message_repo = messaging_service_bundle["message_repository"]

    sender = User(id=2, username="citizen_sender", role=Role.CITIZEN)
    admin = User(id=5, username="admin_user", role=Role.ADMIN)

    message_repo.list_for_report.return_value = []

    event = ReportStatusHistory(id=201, changed_by=admin)
    report = Report(id=10)
    report.status_history = [event]

    recipient = service._resolve_recipient(report, sender)

    assert recipient == admin


def test_resolve_recipient_t4_sender_is_user_no_match(messaging_service_bundle: dict[str, object]) -> None:
    """
    T4: sender.role = USER, messages = [msg(USER)], status_history = [event(USER)]
    Esito Finale: None
    """
    service = messaging_service_bundle["service"]
    message_repo = messaging_service_bundle["message_repository"]

    sender = User(id=2, username="citizen_sender", role=Role.CITIZEN)
    citizen_other1 = User(id=4, username="citizen_other1", role=Role.CITIZEN)
    citizen_other2 = User(id=6, username="citizen_other2", role=Role.CITIZEN)

    msg = Message(id=103, sender=citizen_other1)
    message_repo.list_for_report.return_value = [msg]

    event = ReportStatusHistory(id=202, changed_by=citizen_other2)
    report = Report(id=10)
    report.status_history = [event]

    recipient = service._resolve_recipient(report, sender)

    assert recipient is None
