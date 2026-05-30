from __future__ import annotations

import pytest
from unittest.mock import Mock

from participium.core import AuthorizationError, ValidationError
from participium.models import Message, Report, User
from participium.models.enums import Role
from participium.services.messaging_service import MessagingService

VALID_BODY = "  Test message"
EMPTY_BODY = ""
BLANK_BODY = "   "
MIN_BODY = "a"

AUTHORIZED_SENDER = User(
    id = 1,
    username = "authorized_sender",
    first_name = "Mario",
    last_name = "Rossi",
    email = "mario.rossi@gmail.com",
    role = Role.CITIZEN,
    is_active = True,
    is_email_verified = True,
)

UNAUTHORIZED_SENDER = User(
    id = 2,
    username = "unauthorized_sender",
    first_name = "Alice",
    last_name = "Rossi",
    email = "alice.rossi@gmail.com",
    role = Role.CITIZEN,
    is_active = True,
    is_email_verified = True,
)

RECIPIENT = User(
    id = 3,
    username = "recipient",
    first_name = "Anna",
    last_name = "Petecchi",
    email = "anna.petecchi@gmail.com",
    role = Role.OPERATOR,
    is_active = True,
    is_email_verified = True,
)

REPORT_WITH_RECIPIENT = Report(
    id = 4,
    title = "Report with recipient",
    description = "Report with existing message",
    reporter = AUTHORIZED_SENDER,
    reporter_id = AUTHORIZED_SENDER.id,
    category_id = 1,
)

REPORT_WITHOUT_RECIPIENTS = Report(
    id = 5,
    title = "Report without recipients",
    description = "Report with messages without recipient",
    reporter = AUTHORIZED_SENDER,
    reporter_id = AUTHORIZED_SENDER.id,
    category_id = 1,
)

MESSAGE_WITH_RECIPIENT = Message(
    id = 6,
    report = REPORT_WITH_RECIPIENT,
    report_id = REPORT_WITH_RECIPIENT.id,
    sender = RECIPIENT,
    sender_id = RECIPIENT.id,
    recipient = AUTHORIZED_SENDER,
    recipient_id = AUTHORIZED_SENDER.id,
    body = "Test message",
)
MESSAGE_WITHOUT_RECIPIENT = Message(
    id = 7,
    report=REPORT_WITHOUT_RECIPIENTS,
    report_id=REPORT_WITHOUT_RECIPIENTS.id,
    sender=AUTHORIZED_SENDER,
    sender_id=AUTHORIZED_SENDER.id,
    recipient=None,
    recipient_id=None,
    body="Message without recipient",
)

REPORT_WITH_RECIPIENT.messages = [MESSAGE_WITH_RECIPIENT]
REPORT_WITHOUT_RECIPIENTS.messages = [MESSAGE_WITHOUT_RECIPIENT]
REPORT_WITH_RECIPIENT.status_history = []
REPORT_WITHOUT_RECIPIENTS.status_history = []

# Note: for this test, the sender can access the thread
# if the report is present in sender.reports.
AUTHORIZED_SENDER.reports = [
    REPORT_WITH_RECIPIENT,
    REPORT_WITHOUT_RECIPIENTS,
]

UNAUTHORIZED_SENDER.reports = []


@pytest.fixture
def message_repository():
    repo = Mock()
    repo.list_for_report.side_effect = lambda report_id: {
        REPORT_WITH_RECIPIENT.id: REPORT_WITH_RECIPIENT.messages,
        REPORT_WITHOUT_RECIPIENTS.id: REPORT_WITHOUT_RECIPIENTS.messages,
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
            REPORT_WITH_RECIPIENT,
            UNAUTHORIZED_SENDER,
            VALID_BODY,
            AuthorizationError,
            None,
        ),
        pytest.param(
            REPORT_WITH_RECIPIENT,
            AUTHORIZED_SENDER,
            EMPTY_BODY,
            ValidationError,
            None,
        ),
        pytest.param(
            REPORT_WITHOUT_RECIPIENTS,
            AUTHORIZED_SENDER,
            VALID_BODY,
            ValidationError,
            None,
        ),
        pytest.param(
            REPORT_WITH_RECIPIENT,
            AUTHORIZED_SENDER,
            VALID_BODY,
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
        assert message.recipient_id == RECIPIENT.id
        assert message.body == body.strip()

@pytest.mark.parametrize(
    ("report", "sender", "body", "expected_exception", "expected_result"),
    (
        pytest.param(
            REPORT_WITH_RECIPIENT,
            AUTHORIZED_SENDER,
            EMPTY_BODY,
            ValidationError,
            None,
        ),
        pytest.param(
            REPORT_WITH_RECIPIENT,
            AUTHORIZED_SENDER,
            BLANK_BODY,
            ValidationError,
            None,
        ),
        pytest.param(
            REPORT_WITH_RECIPIENT,
            AUTHORIZED_SENDER,
            MIN_BODY,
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
        assert message.recipient_id == RECIPIENT.id
        assert message.body == body.strip()


