from __future__ import annotations

from participium.services.messaging_service import MessagingService
from participium.core import AuthorizationError, ValidationError

import pytest
from participium.models import Message

# Valori
REPORT_CON_DESTINATARIO = "report_con_destinatario"
REPORT_SENZA_DESTINATARI = "report_senza_destinatari"

SENDER_AUTORIZZATO = "sender_autorizzato"
SENDER_NON_AUTORIZZATO = "sender_non_autorizzato"

BODY_VALIDO = "  Messaggio di prova"
BODY_VUOTO = ""
BODY_BLANK = "   "

# Test cases
TC1 = "TC-01_unauthorized_sender"
TC2 = "TC-02_empty_body"
TC3 = "TC-03_blank_body"
TC4 = "TC-04_no_recipient"
TC5 = "TC-05_success"

@pytest.mark.parametrize(
    "report, sender, body, expected_exception, expected_result",
    [
        pytest.param(
            REPORT_CON_DESTINATARIO,
            SENDER_NON_AUTORIZZATO,
            BODY_VALIDO,
            AuthorizationError,
            None,
            id=TC1,
        ),
        pytest.param(
            REPORT_CON_DESTINATARIO,
            SENDER_AUTORIZZATO,
            BODY_VUOTO,
            ValidationError,
            None,
            id=TC2,
        ),
        pytest.param(
            REPORT_CON_DESTINATARIO,
            SENDER_AUTORIZZATO,
            BODY_BLANK,
            ValidationError,
            None,
            id=TC3,
        ),
        pytest.param(
            REPORT_SENZA_DESTINATARI,
            SENDER_AUTORIZZATO,
            BODY_VALIDO,
            ValidationError,
            None,
            id=TC4,
        ),
        pytest.param(
            REPORT_CON_DESTINATARIO,
            SENDER_AUTORIZZATO,
            BODY_VALIDO,
            None,
            Message,
            id=TC5,
        )
    ],
    indirect = ["report", "sender"],
)


def test_send_message(report, sender, body, expected_exception, expected_result):
    service = MessagingService()

    if expected_exception is not None:
        with pytest.raises(expected_exception):
            service.send_message(report=report, sender=sender, body=body)
    else:
        message = service.send_message(report=report, sender=sender, body=body)
        assert isinstance(message, expected_result)
        assert message.sender == sender
        assert message.body == body
        assert message.report == report
        #assert message.recipient is not None ???
        

# Boundary test cases
B1 = "B-01_empty_body_boundary"
B2 = "B-02_blank_body_boundary"
B3 = "B-03_valid_body_boundary"

@pytest.mark.parametrize(
    "report, sender, body, expected_exception, expected_result",
    [
        pytest.param(
            REPORT_CON_DESTINATARIO,
            SENDER_AUTORIZZATO,
            "",
            ValidationError,
            None,
            id=B1,
        ),
        pytest.param(
            REPORT_CON_DESTINATARIO,
            SENDER_AUTORIZZATO,
            "  ",
            ValidationError,
            None,
            id=B2,
        ),
        pytest.param(
            REPORT_CON_DESTINATARIO,
            SENDER_AUTORIZZATO,
            "a",
            None,
            Message,
            id=B3,
        ),
    ],
    indirect=["report", "sender"],
)
def test_send_message_boundaries(report, sender, body, expected_exception, expected_result):
    service = MessagingService()

    if expected_exception is not None:
        with pytest.raises(expected_exception):
            service.send_message(report=report, sender=sender, body=body)
    else:
        message = service.send_message(report=report, sender=sender, body=body)
        assert isinstance(message, expected_result)
        assert message.sender == sender
        assert message.report == report
        assert message.body == body