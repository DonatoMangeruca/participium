from __future__ import annotations

import pytest

from participium.models import User, Report, Message
from participium.services.messaging_service import MessagingService
from participium.core import AuthorizationError, ValidationError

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
    is_active = True,
    is_email_verified = True,
)

SENDER_NON_AUTORIZZATO = User(
    id = 2,
    username = "sender_non_autorizzato",
    first_name = "Alice",
    last_name = "Rossi",
    email = "alice.rossi@gmail.com",
    is_active = True,
    is_email_verified = True,
)

DESTINATARIO = User(
    id = 3,
    username = "destinatario",
    first_name = "Anna",
    last_name = "Petecchi",
    email = "anna.petecchi@gmail.com",
    is_active = True,
    is_email_verified = True,
)

REPORT_CON_DESTINATARIO = Report(
    id = 4,
    title = "Report con destinatario",
    description = "Report con messaggio esistente",
    reporter = SENDER_AUTORIZZATO,
    reporter_id = SENDER_AUTORIZZATO.id,
)

REPORT_SENZA_DESTINATARI = Report(
    id = 5,
    title = "Report senza destinatari",
    description = "Report con messaggi senza destinatario",
    reporter = SENDER_AUTORIZZATO,
    reporter_id = SENDER_AUTORIZZATO.id,
)

MESSAGGIO_CON_DESTINATARIO = Message(
    id = 6,
    report = REPORT_CON_DESTINATARIO,
    report_id = REPORT_CON_DESTINATARIO.id,
    sender = SENDER_AUTORIZZATO,
    sender_id = SENDER_AUTORIZZATO.id,
    recipient = DESTINATARIO,
    recipient_id = DESTINATARIO.id,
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

# Nota: ai fini del test, il sender può accedere al thread
# se il report è presente nella lista sender.reports.
SENDER_AUTORIZZATO.reports = [
    REPORT_CON_DESTINATARIO,
    REPORT_SENZA_DESTINATARI,
]

SENDER_NON_AUTORIZZATO.reports = []

@pytest.mark.skip(reason="Disabled.")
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
):
    service = MessagingService()

    if expected_exception is not None:
        with pytest.raises(expected_exception):
            service.send_message(report=report, sender=sender, body=body)
    else:
        message = service.send_message(report=report, sender=sender, body=body)

        assert isinstance(message, expected_result)
        assert message.report == report
        assert message.report_id == report.id
        assert message.sender == sender
        assert message.sender_id == sender.id
        assert message.recipient == DESTINATARIO
        assert message.recipient_id == DESTINATARIO.id
        assert message.body == body

@pytest.mark.skip(reason="Disabled.")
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
):
    service = MessagingService()

    if expected_exception is not None:
        with pytest.raises(expected_exception):
            service.send_message(report=report, sender=sender, body=body)
    else:
        message = service.send_message(report=report, sender=sender, body=body)

        assert isinstance(message, expected_result)
        assert message.report == report
        assert message.report_id == report.id
        assert message.sender == sender
        assert message.sender_id == sender.id
        assert message.recipient == DESTINATARIO
        assert message.recipient_id == DESTINATARIO.id
        assert message.body == body


