from __future__ import annotations

from types import SimpleNamespace

import pytest

from participium.services.email_service import ConsoleEmailGateway, SmtpEmailGateway, build_email_gateway


@pytest.mark.integration
class TestEmailService:
    def test_console_email_gateway_writes_message_to_outbox(self, tmp_path):
        gateway = ConsoleEmailGateway(outbox_dir=tmp_path, sender="noreply@participium.local")

        gateway.send(
            recipient="citizen@example.com",
            subject="Report update",
            body="Your report has been updated.",
        )

        messages = list(tmp_path.iterdir())
        assert len(messages) == 1

        content = messages[0].read_text(encoding="utf-8")
        assert "FROM: noreply@participium.local" in content
        assert "TO: citizen@example.com" in content
        assert "SUBJECT: Report update" in content
        assert "Your report has been updated." in content

    def test_build_email_gateway_returns_console_gateway_when_backend_is_not_smtp(self, tmp_path):
        settings = SimpleNamespace(
            mail_backend="console",
            smtp_host=None,
            smtp_port=587,
            smtp_username=None,
            smtp_password=None,
            smtp_use_tls=True,
            mail_from="noreply@participium.local",
            mail_outbox_dir=tmp_path,
        )

        gateway = build_email_gateway(settings)

        assert isinstance(gateway, ConsoleEmailGateway)
        assert gateway.outbox_dir == tmp_path
        assert gateway.sender == "noreply@participium.local"

    def test_build_email_gateway_returns_console_gateway_when_smtp_host_is_missing(self, tmp_path):
        settings = SimpleNamespace(
            mail_backend="smtp",
            smtp_host=None,
            smtp_port=587,
            smtp_username="user",
            smtp_password="password",
            smtp_use_tls=True,
            mail_from="noreply@participium.local",
            mail_outbox_dir=tmp_path,
        )

        gateway = build_email_gateway(settings)

        assert isinstance(gateway, ConsoleEmailGateway)

    def test_build_email_gateway_returns_smtp_gateway_when_smtp_is_configured(self, tmp_path):
        settings = SimpleNamespace(
            mail_backend="smtp",
            smtp_host="smtp.example.com",
            smtp_port=2525,
            smtp_username="user",
            smtp_password="password",
            smtp_use_tls=True,
            mail_from="noreply@participium.local",
            mail_outbox_dir=tmp_path,
        )

        gateway = build_email_gateway(settings)

        assert isinstance(gateway, SmtpEmailGateway)
        assert gateway.host == "smtp.example.com"
        assert gateway.port == 2525
        assert gateway.username == "user"
        assert gateway.password == "password"
        assert gateway.sender == "noreply@participium.local"
        assert gateway.use_tls is True

    def test_smtp_email_gateway_sends_message_with_tls_and_credentials(self, monkeypatch):
        smtp_instances = []

        class FakeSmtp:
            def __init__(self, host, port, timeout):
                self.host = host
                self.port = port
                self.timeout = timeout
                self.started_tls = False
                self.login_calls = []
                self.sent_messages = []
                smtp_instances.append(self)

            def __enter__(self):
                return self

            def __exit__(self, exc_type, exc, traceback):
                return False

            def starttls(self):
                self.started_tls = True

            def login(self, username, password):
                self.login_calls.append((username, password))

            def send_message(self, message):
                self.sent_messages.append(message)

        monkeypatch.setattr("participium.services.email_service.smtplib.SMTP", FakeSmtp)
        gateway = SmtpEmailGateway(
            host="smtp.example.com",
            port=2525,
            username="user",
            password="password",
            sender="noreply@participium.local",
            use_tls=True,
        )

        gateway.send(
            recipient="citizen@example.com",
            subject="Report update",
            body="Your report has been updated.",
        )

        assert len(smtp_instances) == 1
        smtp = smtp_instances[0]
        assert smtp.host == "smtp.example.com"
        assert smtp.port == 2525
        assert smtp.timeout == 10
        assert smtp.started_tls is True
        assert smtp.login_calls == [("user", "password")]
        assert len(smtp.sent_messages) == 1

        message = smtp.sent_messages[0]
        assert message["From"] == "noreply@participium.local"
        assert message["To"] == "citizen@example.com"
        assert message["Subject"] == "Report update"
        assert message.get_content() == "Your report has been updated.\n"

    def test_smtp_email_gateway_skips_tls_and_login_when_not_configured(self, monkeypatch):
        smtp_instances = []

        class FakeSmtp:
            def __init__(self, host, port, timeout):
                self.started_tls = False
                self.login_calls = []
                self.sent_messages = []
                smtp_instances.append(self)

            def __enter__(self):
                return self

            def __exit__(self, exc_type, exc, traceback):
                return False

            def starttls(self):
                self.started_tls = True

            def login(self, username, password):
                self.login_calls.append((username, password))

            def send_message(self, message):
                self.sent_messages.append(message)

        monkeypatch.setattr("participium.services.email_service.smtplib.SMTP", FakeSmtp)
        gateway = SmtpEmailGateway(
            host="smtp.example.com",
            port=2525,
            username=None,
            password=None,
            sender="noreply@participium.local",
            use_tls=False,
        )

        gateway.send(
            recipient="citizen@example.com",
            subject="Report update",
            body="Your report has been updated.",
        )

        smtp = smtp_instances[0]
        assert smtp.started_tls is False
        assert smtp.login_calls == []
        assert len(smtp.sent_messages) == 1
