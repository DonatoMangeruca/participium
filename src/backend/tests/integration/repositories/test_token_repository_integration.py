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
        ["input_data", "token_str", "expires_at", "user", "expected_exception"],
        [
            [
                TEST_ADD_INPUT,
                "token_str",
                datetime.fromisoformat("2000-01-01"),
                "user1",
                False
            ],
            [
                TEST_ADD_INPUT,
                None,
                datetime.fromisoformat("2000-01-01"),
                "user1",
                True
            ],
            [
                TEST_ADD_INPUT,
                "token_str",
                None,
                "user1",
                True
            ],
            [
                TEST_ADD_INPUT,
                "token_str",
                datetime.fromisoformat("2000-01-01"),
                None,
                True
            ],
        ]
    )
    def test_add(self, session, repository, input_data, token_str, expires_at, user, expected_exception):
        input_data.setup_and_commit(session)
        user = input_data.get_by_id(user)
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
        ["input_data", "token_str", "expected_token"],
        [
            [
                TEST_GET_BY_TOKEN_INPUT,
                "token1_user1",
                "token1"
            ],
            [
                TEST_GET_BY_TOKEN_INPUT,
                "invalid_token",
                None
            ],
        ],
    )
    def test_get_by_token(self, session, repository, input_data, token_str, expected_token):
        input_data.setup_and_commit(session)
        res = repository.get_by_token(token_str)
        if expected_token is not None:
            token = input_data.get_by_id(expected_token)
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
            ["input_data", "user", "expected_tokens"],
            [
                [
                    TEST_LIST_FOR_USER_INPUT,
                    "user1",
                    ["token1", "token2"]
                ],
                [
                    TEST_LIST_FOR_USER_INPUT,
                    "user2",
                    ["token3"]
                ],
                [
                    TEST_LIST_FOR_USER_INPUT,
                    "user3",
                    []
                ]
            ]
    )
    def test_list_for_user(self, session, repository, input_data, user, expected_tokens):
        input_data.setup_and_commit(session)
        tokens = [input_data.get_by_id(token) for token in expected_tokens]
        res = repository.list_for_user(input_data.get_by_id(user).id)
        assert len(res) == len(tokens)
        for token in res:
            assert token in tokens