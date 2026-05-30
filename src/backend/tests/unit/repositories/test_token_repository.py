import pytest
from unittest.mock import Mock

from sqlalchemy.orm import Session

from participium.models.token import EmailVerificationToken
from participium.repositories.token_repository import TokenRepository
from tests.unit.fixtures import session_mock


@pytest.mark.unit
class TestTokenRepository:
    @pytest.fixture
    def token_repository(self, session_mock):
        return TokenRepository(session_mock)

    def test_add(self, token_repository, session_mock):
        token = EmailVerificationToken(
            id=1,
            user_id=1,
            token="token_str",
        )

        result = token_repository.add(token)

        session_mock.add.assert_called_once_with(token)
        assert result == token

    def test_get_by_token(self, token_repository, session_mock):
        token = EmailVerificationToken(
            id=1,
            user_id=1,
            token="token_str",
        )

        session_mock.scalar.return_value = token

        result = token_repository.get_by_token("prova")

        session_mock.scalar.assert_called_once()
        assert result == token

    def test_list_for_user(self, token_repository, session_mock):
        tokens = [
            EmailVerificationToken(
                id=1,
                user_id=1,
                token="prova1",
            ),
            EmailVerificationToken(
                id=1,
                user_id=1,
                token="prova2",
            ),
        ]

        session_mock.scalars.return_value = tokens

        result = token_repository.list_for_user(1)

        session_mock.scalars.assert_called_once()
        assert result == tokens