import pytest
from types import SimpleNamespace
from unittest.mock import Mock, patch

from participium.services.email_service import (
    BaseEmailGateway,
    ConsoleEmailGateway,
    SmtpEmailGateway,
    build_email_gateway,
)


RECIPIENT = "citizen@example.com"
SUBJECT = "Report update"
BODY = "Your report has been updated."
SENDER = "noreply@participium.test"

SMTP_HOST = "smtp.example.com"
SMTP_PORT = 587
SMTP_USERNAME = "smtp-user"
SMTP_PASSWORD = "smtp-password"

def make_settings(
    mail_backend="console",
    smtp_host=None,
    smtp_port=SMTP_PORT,
    smtp_username=None,
    smtp_password=None,
    smtp_use_tls=False,
    mail_from=SENDER,
    mail_outbox_dir=None,
):
    return SimpleNamespace(
        mail_backend=mail_backend,
        smtp_host=smtp_host,
        smtp_port=smtp_port,
        smtp_username=smtp_username,
        smtp_password=smtp_password,
        smtp_use_tls=smtp_use_tls,
        mail_from=mail_from,
        mail_outbox_dir=mail_outbox_dir,
    )


def test_base_email_gateway_simulates_send(capsys):
    gateway = BaseEmailGateway()

    gateway.send(RECIPIENT, SUBJECT, BODY)

    captured = capsys.readouterr()
    assert captured.out == "Simulating email send operation.\n"


def test_console_email_gateway_creates_outbox_directory(tmp_path):
    outbox_dir = tmp_path / "mail" / "outbox"

    ConsoleEmailGateway(outbox_dir=outbox_dir, sender=SENDER)

    assert outbox_dir.exists()


def test_console_email_gateway_writes_email_to_outbox(tmp_path):
    gateway = ConsoleEmailGateway(outbox_dir=tmp_path, sender=SENDER)

    gateway.send(RECIPIENT, SUBJECT, BODY)

    outbox_files = list(tmp_path.iterdir())
    assert len(outbox_files) == 1
    assert outbox_files[0].suffix == ".txt"
    assert outbox_files[0].read_text(encoding="utf-8") == (
        f"FROM: {SENDER}\n"
        f"TO: {RECIPIENT}\n"
        f"SUBJECT: {SUBJECT}\n"
        f"\n"
        f"{BODY}\n"
    )


def test_smtp_email_gateway_sends_message_with_tls_and_login():
    smtp = Mock()
    smtp_context = Mock()
    smtp_context.__enter__ = Mock(return_value=smtp)
    smtp_context.__exit__ = Mock(return_value=None)

    with patch("participium.services.email_service.smtplib.SMTP", return_value=smtp_context) as smtp_class:
        gateway = SmtpEmailGateway(
            host=SMTP_HOST,
            port=SMTP_PORT,
            username=SMTP_USERNAME,
            password=SMTP_PASSWORD,
            sender=SENDER,
            use_tls=True,
        )

        gateway.send(RECIPIENT, SUBJECT, BODY)

    smtp_class.assert_called_once_with(SMTP_HOST, SMTP_PORT, timeout=10)
    smtp.starttls.assert_called_once_with()
    smtp.login.assert_called_once_with(SMTP_USERNAME, SMTP_PASSWORD)
    smtp.send_message.assert_called_once()

    message = smtp.send_message.call_args.args[0]
    assert message["From"] == SENDER
    assert message["To"] == RECIPIENT
    assert message["Subject"] == SUBJECT
    assert message.get_content() == f"{BODY}\n"


def test_smtp_email_gateway_skips_tls_and_login_when_disabled():
    smtp = Mock()
    smtp_context = Mock()
    smtp_context.__enter__ = Mock(return_value=smtp)
    smtp_context.__exit__ = Mock(return_value=None)

    with patch("participium.services.email_service.smtplib.SMTP", return_value=smtp_context):
        gateway = SmtpEmailGateway(
            host=SMTP_HOST,
            port=SMTP_PORT,
            username=None,
            password=None,
            sender=SENDER,
            use_tls=False,
        )

        gateway.send(RECIPIENT, SUBJECT, BODY)

    smtp.starttls.assert_not_called()
    smtp.login.assert_not_called()
    smtp.send_message.assert_called_once()


def test_build_email_gateway_returns_smtp_gateway_when_backend_and_host_are_configured(tmp_path):
    settings = make_settings(
        mail_backend="smtp",
        smtp_host=SMTP_HOST,
        smtp_username=SMTP_USERNAME,
        smtp_password=SMTP_PASSWORD,
        smtp_use_tls=True,
        mail_outbox_dir=tmp_path,
    )

    gateway = build_email_gateway(settings)

    assert isinstance(gateway, SmtpEmailGateway)
    assert gateway.host == SMTP_HOST
    assert gateway.port == SMTP_PORT
    assert gateway.username == SMTP_USERNAME
    assert gateway.password == SMTP_PASSWORD
    assert gateway.sender == SENDER
    assert gateway.use_tls is True


def test_build_email_gateway_returns_console_gateway_when_backend_is_not_smtp(tmp_path):
    settings = make_settings(mail_backend="console", mail_outbox_dir=tmp_path)

    gateway = build_email_gateway(settings)

    assert isinstance(gateway, ConsoleEmailGateway)
    assert gateway.outbox_dir == tmp_path
    assert gateway.sender == SENDER


def test_build_email_gateway_returns_console_gateway_when_smtp_host_is_missing(tmp_path):
    settings = make_settings(mail_backend="smtp", smtp_host=None, mail_outbox_dir=tmp_path)

    gateway = build_email_gateway(settings)

    assert isinstance(gateway, ConsoleEmailGateway)
