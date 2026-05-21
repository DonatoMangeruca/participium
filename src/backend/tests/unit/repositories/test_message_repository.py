import pytest
from unittest.mock import Mock
from sqlalchemy.orm import Session
from participium.models.message import Message
from participium.repositories.message_repository import MessageRepository

@pytest.fixture
def session_mock():
    return Mock(spec = Session)

@pytest.fixture
def message_repository(session_mock):
    return MessageRepository(session_mock)

def test_add(message_repository, session_mock):
    message = Message(report_id = 1, body = "Messaggio di prova")
    result = message_repository.add(message)

    session_mock.add.assert_called_once_with(message)
    assert result == message

def test_list_for_report(message_repository, session_mock):
    messages = [
        Message(id = 1, report_id = 1, body = "Primo messaggio di prova"),
        Message(id = 2, report_id = 1, body = "Secondo messaggio di prova"),
    ]

    session_mock.scalars.return_value = messages
    result = message_repository.list_for_report(1)
    session_mock.scalars.assert_called_once()
    assert result == messages

