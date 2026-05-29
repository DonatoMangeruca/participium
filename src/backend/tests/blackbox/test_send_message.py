from __future__ import annotations

import pytest
from unittest.mock import Mock

from participium.core import AuthorizationError, ValidationError
from participium.models import Message, Report, User
from participium.models.enums import Role
from participium.services.messaging_service import MessagingService

BODY_VALIDO = "  Messaggio di prova"
BODY_VUOTO = ""
BODY_BLANK = "   "
BODY_MINIMO = "a"

SENDER_AUTORIZZATO = User(
    id = 1,
    username = "sender_autorizzato",
    first_name = "Mario",
    last_name = "Rossi",
    email = "mario.rossi@gmail.com",
    role = Role.CITIZEN,
    is_active = True,
    is_email_verified = True,
)

SENDER_NON_AUTORIZZATO = User(
    id = 2,
    username = "sender_non_autorizzato",
    first_name = "Alice",
    last_name = "Rossi",
    email = "alice.rossi@gmail.com",
    role = Role.CITIZEN,
    is_active = True,
    is_email_verified = True,
)

DESTINATARIO = User(
    id = 3,
    username = "destinatario",
    first_name = "Anna",
    last_name = "Petecchi",
    email = "anna.petecchi@gmail.com",
    role = Role.OPERATOR,
    is_active = True,
    is_email_verified = True,
)

REPORT_CON_DESTINATARIO = Report(
    id = 4,
    title = "Report con destinatario",
    description = "Report con messaggio esistente",
    reporter = SENDER_AUTORIZZATO,
    reporter_id = SENDER_AUTORIZZATO.id,
    category_id = 1,
)

REPORT_SENZA_DESTINATARI = Report(
    id = 5,
    title = "Report senza destinatari",
    description = "Report con messaggi senza destinatario",
    reporter = SENDER_AUTORIZZATO,
    reporter_id = SENDER_AUTORIZZATO.id,
    category_id = 1,
)

MESSAGGIO_CON_DESTINATARIO = Message(
    id = 6,
    report = REPORT_CON_DESTINATARIO,
    report_id = REPORT_CON_DESTINATARIO.id,
    sender = DESTINATARIO,
    sender_id = DESTINATARIO.id,
    recipient = SENDER_AUTORIZZATO,
    recipient_id = SENDER_AUTORIZZATO.id,
    body = "Messaggio di prova",
)
MESSAGGIO_SENZA_DESTINATARIO = Message(
    id = 7,
    report=REPORT_SENZA_DESTINATARI,
    report_id=REPORT_SENZA_DESTINATARI.id,
    sender=SENDER_AUTORIZZATO,
    sender_id=SENDER_AUTORIZZATO.id,
    recipient=None,
    recipient_id=None,
    body="Messaggio senza destinatario",
)

REPORT_CON_DESTINATARIO.messages = [MESSAGGIO_CON_DESTINATARIO]
REPORT_SENZA_DESTINATARI.messages = [MESSAGGIO_SENZA_DESTINATARIO]
REPORT_CON_DESTINATARIO.status_history = []
REPORT_SENZA_DESTINATARI.status_history = []

# Nota: ai fini del test, il sender può accedere al thread
# se il report è presente nella lista sender.reports.
SENDER_AUTORIZZATO.reports = [
    REPORT_CON_DESTINATARIO,
    REPORT_SENZA_DESTINATARI,
]

SENDER_NON_AUTORIZZATO.reports = []


@pytest.fixture
def message_repository():
    repo = Mock()
    repo.list_for_report.side_effect = lambda report_id: {
        REPORT_CON_DESTINATARIO.id: REPORT_CON_DESTINATARIO.messages,
        REPORT_SENZA_DESTINATARI.id: REPORT_SENZA_DESTINATARI.messages,
    }.get(report_id, [])
    return repo


@pytest.fixture
def messaging_service(message_repository):
    session = Mock()
    notification_service = Mock()
    return MessagingService(
        session=session,
        message_repository=message_repository,
        notification_service=notification_service,
    )

@pytest.mark.parametrize(
    ("report", "sender", "body", "expected_exception", "expected_result"),
    (
        pytest.param(
            REPORT_CON_DESTINATARIO,
            SENDER_NON_AUTORIZZATO,
            BODY_VALIDO,
            AuthorizationError,
            None,
        ),
        pytest.param(
            REPORT_CON_DESTINATARIO,
            SENDER_AUTORIZZATO,
            BODY_VUOTO,
            ValidationError,
            None,
        ),
        pytest.param(
            REPORT_SENZA_DESTINATARI,
            SENDER_AUTORIZZATO,
            BODY_VALIDO,
            ValidationError,
            None,
        ),
        pytest.param(
            REPORT_CON_DESTINATARIO,
            SENDER_AUTORIZZATO,
            BODY_VALIDO,
            None,
            Message,
        ),
    ),
)
def test_send_message(
    report,
    sender,
    body,
    expected_exception,
    expected_result,
    messaging_service,
):
    if expected_exception is not None:
        with pytest.raises(expected_exception):
            messaging_service.send_message(report=report, sender=sender, body=body)
    else:
        message = messaging_service.send_message(report=report, sender=sender, body=body)

        assert isinstance(message, expected_result)
        assert message.report_id == report.id
        assert message.sender_id == sender.id
        assert message.recipient_id == DESTINATARIO.id
        assert message.body == body.strip()

@pytest.mark.parametrize(
    ("report", "sender", "body", "expected_exception", "expected_result"),
    (
        pytest.param(
            REPORT_CON_DESTINATARIO,
            SENDER_AUTORIZZATO,
            BODY_VUOTO,
            ValidationError,
            None,
        ),
        pytest.param(
            REPORT_CON_DESTINATARIO,
            SENDER_AUTORIZZATO,
            BODY_BLANK,
            ValidationError,
            None,
        ),
        pytest.param(
            REPORT_CON_DESTINATARIO,
            SENDER_AUTORIZZATO,
            BODY_MINIMO,
            None,
            Message,
        ),
    ),
)
def test_send_message_body_boundaries(
    report,
    sender,
    body,
    expected_exception,
    expected_result,
    messaging_service,
):
    if expected_exception is not None:
        with pytest.raises(expected_exception):
            messaging_service.send_message(report=report, sender=sender, body=body)
    else:
        message = messaging_service.send_message(report=report, sender=sender, body=body)

        assert isinstance(message, expected_result)
        assert message.report_id == report.id
        assert message.sender_id == sender.id
        assert message.recipient_id == DESTINATARIO.id
        assert message.body == body.strip()


