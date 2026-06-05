import pytest
from participium.models.token import EmailVerificationToken
from participium.models.user import User
from participium.repositories.token_repository import TokenRepository
from tests.integration.fixtures import session, TestData
from sqlalchemy.exc import IntegrityError
from datetime import datetime

@pytest.mark.integration
class TestTokenRepository:
    @pytest.fixture
    def repository(self, session):
        return TokenRepository(session)
    
    TEST_ADD_INPUT = TestData({
        "user1": (User, {
            "username": "username1",
            "email": "user1@mail.com",
            "first_name": "first1",
            "last_name": "last1",
            "password_hash": "pass_hash1"
        }),
        "user2": (User, {
            "username": "username2",
            "email": "user2@mail.com",
            "first_name": "first2",
            "last_name": "last2",
            "password_hash": "pass_hash2"
        })
    })

    @pytest.mark.parametrize(
        ["token_str", "expires_at", "user", "expected_exception"],
        [
            [
                "token_str",
                datetime.fromisoformat("2000-01-01"),
                "user1",
                False
            ],
            [
                None,
                datetime.fromisoformat("2000-01-01"),
                "user1",
                True
            ],
            [
                "token_str",
                None,
                "user1",
                True
            ],
            [
                "token_str",
                datetime.fromisoformat("2000-01-01"),
                None,
                True
            ],
        ]
    )
    def test_add(self, session, repository, token_str, expires_at, user, expected_exception):
        self.TEST_ADD_INPUT.setup_and_commit(session)
        user = self.TEST_ADD_INPUT.get_by_id(user)
        token = EmailVerificationToken(
            user_id=user.id if user is not None else None,
            token=token_str,
            expires_at=expires_at
        )
        if expected_exception:
            with pytest.raises(IntegrityError):
                repository.add(token)
                session.commit()
        else:
            repository.add(token)
            session.commit()
            added = session.get(EmailVerificationToken, token.id)
            assert added.id == token.id
            assert added.user_id == token.user_id
            assert added.token == token.token
            assert added.expires_at == token.expires_at
    
    TEST_GET_BY_TOKEN_INPUT = TestData({
        "user1": (User, {
            "username": "username1",
            "email": "user1@mail.com",
            "first_name": "first1",
            "last_name": "last1",
            "password_hash": "pass_hash1"
        }),
        "token1": (EmailVerificationToken, {
            "user": "user1",
            "token": "token1_user1",
            "expires_at": datetime.fromisoformat("2000-01-01")
        })
    })

    @pytest.mark.parametrize(
        ["token_str", "expected_token"],
        [
            [
                "token1_user1",
                "token1"
            ],
            [
                "invalid_token",
                None
            ],
        ],
    )
    def test_get_by_token(self, session, repository, token_str, expected_token):
        self.TEST_GET_BY_TOKEN_INPUT.setup_and_commit(session)
        res = repository.get_by_token(token_str)
        if expected_token is not None:
            token = self.TEST_GET_BY_TOKEN_INPUT.get_by_id(expected_token)
            assert res.id == token.id
            assert res.token == token.token
            assert res.user_id == res.user_id

    TEST_LIST_FOR_USER_INPUT = TestData({
        "user1": (User, {
            "username": "username1",
            "email": "user1@mail.com",
            "first_name": "first1",
            "last_name": "last1",
            "password_hash": "pass_hash1"
        }),
        "user2": (User, {
            "username": "username2",
            "email": "user2@mail.com",
            "first_name": "first2",
            "last_name": "last2",
            "password_hash": "pass_hash2"
        }),
        "user3": (User, {
            "username": "username3",
            "email": "user3@mail.com",
            "first_name": "first3",
            "last_name": "last3",
            "password_hash": "pass_hash3"
        }),
        "token1": (EmailVerificationToken, {
            "user": "user1",
            "token": "token1_user1",
            "expires_at": datetime.fromisoformat("2000-01-01")
        }),
        "token2": (EmailVerificationToken, {
            "user": "user1",
            "token": "token2_user1",
            "expires_at": datetime.fromisoformat("2000-01-01")
        }),
        "token3": (EmailVerificationToken, {
            "user": "user2",
            "token": "token1_user2",
            "expires_at": datetime.fromisoformat("2000-01-01")
        })
    })

    @pytest.mark.parametrize(
            ["user", "expected_tokens"],
            [
                [
                    "user1",
                    ["token1", "token2"]
                ],
                [
                    "user2",
                    ["token3"]
                ],
                [
                    "user3",
                    []
                ]
            ]
    )
    def test_list_for_user(self, session, repository, user, expected_tokens):
        self.TEST_LIST_FOR_USER_INPUT.setup_and_commit(session)
        tokens = [self.TEST_LIST_FOR_USER_INPUT.get_by_id(token) for token in expected_tokens]
        res = repository.list_for_user(self.TEST_LIST_FOR_USER_INPUT.get_by_id(user).id)
        assert len(res) == len(tokens)
        for token in res:
            assert token in tokens