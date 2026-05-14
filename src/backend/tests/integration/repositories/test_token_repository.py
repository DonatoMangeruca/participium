import pytest
from tests.integration.fixtures import TestSession
from participium.models.token import EmailVerificationToken
from participium.models.user import User
from participium.repositories.token_repository import TokenRepository
import datetime

USER1 = User(
    username="username1",
    email="user1@mail.com",
    first_name="first_name1",
    last_name="last_name1",
    password_hash = "password_hash"
)
USER2 = User(
    username="username2",
    email="user2@mail.com",
    first_name="first_name2",
    last_name="last_name2",
    password_hash = "password_hash"
)
USER3 = User(
    username="username3",
    email="user3@mail.com",
    first_name="first_name3",
    last_name="last_name3",
    password_hash = "password_hash"
)

TOKEN1 = EmailVerificationToken(
    user = USER1,
    token = "token1",
    expires_at = datetime.datetime.fromisoformat("2000-01-01")
)
TOKEN2 = EmailVerificationToken(
    user = USER1,
    token = "token2",
    expires_at = datetime.datetime.fromisoformat("2000-10-10")
)
TOKEN3 = EmailVerificationToken(
    user = USER2,
    token = "token3",
    expires_at = datetime.datetime.fromisoformat("2002-05-08")
)

@pytest.mark.integration
class TestTokenRepository(TestSession):
    @pytest.fixture(autouse=True)
    def setup_repository(self, setup_session):
        self.repository = TokenRepository(self.session)
        yield

    @pytest.mark.parametrize(
        ["token_str", "expected_token"],
        [
            [TOKEN1.token, TOKEN1],
            [TOKEN2.token, TOKEN2],
            [TOKEN3.token, TOKEN3],
            ["invalid_token", None],
            [None, None]
        ]
    )
    def test_get_by_token(self, token_str, expected_token):
        self.session.add_all([USER1, USER2, USER3])
        self.session.add_all([TOKEN1, TOKEN2, TOKEN3])
        self.session.commit()
        
        token = self.repository.get_by_token(token_str)
        if expected_token is None:
            assert token is None
        else:
            assert token.token == expected_token.token
            assert token.user == expected_token.user
    
    @pytest.mark.parametrize(
        ["user", "expected_tokens"],
        [
            [USER1, [TOKEN1, TOKEN2]],
            [USER2, [TOKEN3]],
            [USER3, []],
            [None, []]
        ]
    )
    def test_list_for_user(self, user, expected_tokens):
        self.session.add_all([USER1, USER2, USER3])
        self.session.add_all([TOKEN1, TOKEN2, TOKEN3])
        self.session.commit()
        
        tokens = self.repository.list_for_user(user.id if user is not None else None)
        assert len(tokens) == len(expected_tokens)
        token_ids = [token.id for token in expected_tokens]
        listed_token_ids = [token.id for token in tokens]
        for id in listed_token_ids:
            assert id in token_ids