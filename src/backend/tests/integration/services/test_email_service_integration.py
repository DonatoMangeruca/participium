from types import SimpleNamespace

import pytest

from participium.services.email_service import ConsoleEmailGateway, build_email_gateway

# test di integrazione per comunicazione tra email service e gateway
# - Verifica che ConsoleEmailGateway scriva davvero un file su filesystem usando tmp_path.
# - Verifica che build_email_gateway() con backend console costruisca un gateway reale e che quel gateway scriva nell’outbox.


RECIPIENT = "citizen@example.com"
SUBJECT = "Report update"
BODY = "Your report has been updated."
SENDER = "noreply@participium.local"


def make_settings(mail_outbox_dir):
    return SimpleNamespace(
        mail_backend="console",
        smtp_host=None,
        smtp_port=587,
        smtp_username=None,
        smtp_password=None,
        smtp_use_tls=False,
        mail_from=SENDER,
        mail_outbox_dir=mail_outbox_dir,
    )


@pytest.mark.integration
class TestEmailServiceIntegration:
    def test_console_email_gateway_writes_message_to_outbox(self, tmp_path):
        gateway = ConsoleEmailGateway(outbox_dir=tmp_path, sender=SENDER)

        gateway.send(
            recipient=RECIPIENT,
            subject=SUBJECT,
            body=BODY,
        )

        messages = list(tmp_path.iterdir())
        assert len(messages) == 1

        content = messages[0].read_text(encoding="utf-8")
        assert content == (
            f"FROM: {SENDER}\n"
            f"TO: {RECIPIENT}\n"
            f"SUBJECT: {SUBJECT}\n"
            f"\n"
            f"{BODY}\n"
        )

    def test_build_email_gateway_console_backend_writes_message_to_outbox(self, tmp_path):
        settings = make_settings(mail_outbox_dir=tmp_path)
        gateway = build_email_gateway(settings)

        gateway.send(
            recipient=RECIPIENT,
            subject=SUBJECT,
            body=BODY,
        )

        messages = list(tmp_path.iterdir())
        assert len(messages) == 1
        assert isinstance(gateway, ConsoleEmailGateway)
