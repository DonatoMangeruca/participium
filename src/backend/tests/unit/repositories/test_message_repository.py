import pytest

from participium.models.message import Message
from participium.repositories.message_repository import MessageRepository
from tests.unit.fixtures import session_mock

@pytest.mark.unit
class TestMessageRepository:
    @pytest.fixture
    def message_repository(self, session_mock):
        return MessageRepository(session_mock)

    def test_add(self, message_repository, session_mock):
        message = Message(report_id=1, body="message_body1")

        result = message_repository.add(message)

        session_mock.add.assert_called_once_with(message)
        assert result == message

    def test_list_for_report(self, message_repository, session_mock):
        messages = [
            Message(id=1, report_id=1, body="message_body1"),
            Message(id=2, report_id=1, body="message_body2"),
        ]

        session_mock.scalars.return_value = messages

        result = message_repository.list_for_report(1)

        session_mock.scalars.assert_called_once()
        assert result == messages

