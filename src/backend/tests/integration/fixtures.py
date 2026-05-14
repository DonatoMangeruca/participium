import pytest

from participium.database import open_connection, close_connection, create_all, get_session, remove_session
from participium.models.enums import Role
from participium.models.user import User
from participium.models.token import EmailVerificationToken
from participium.models.category import Category
from datetime import datetime
import typing

class TestSession:
    @pytest.fixture(autouse=True)
    def setup_session(self, monkeypatch):
        monkeypatch.setenv("DATABASE_URL", "sqlite+pysqlite:///:memory:")
        open_connection()
        create_all()
        self.session = get_session()
        try:
            yield self.session
        finally:
            close_connection()
            remove_session()

@pytest.fixture
def session(monkeypatch: pytest.MonkeyPatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite+pysqlite:///:memory:")
    open_connection()
    create_all()
    try:
        yield get_session()
    finally:
        close_connection()
        remove_session()

@pytest.fixture
def user_factory(session):
    def _create_user(
            username,
            email,
            first_name,
            last_name,
            password_hash="hash",
            role=Role.CITIZEN,
            category_id=None,
            is_active=True,
            is_email_verified=False,
            email_notifications_enabled=True,
            profile_picture_path=None
        ):
        user = User(
            username=username,
            email=email,
            first_name=first_name,
            last_name=last_name,
            password_hash=password_hash,
            role=role,
            category_id=category_id,
            is_active=is_active,
            is_email_verified=is_email_verified,
            email_notifications_enabled=email_notifications_enabled,
            profile_picture_path=profile_picture_path
        )
        session.add(user)
        session.commit()
        return user
    return _create_user

@pytest.fixture
def token_factory(session):
    def _create_token(
            user_id,
            token,
            expires_at,
            is_used=False
    ):
        token = EmailVerificationToken(
            user_id=user_id,
            token=token,
            expires_at=datetime.fromisoformat(expires_at),
            is_used=is_used
        )
        session.add(token)
        session.commit()
        return token
    return _create_token

@pytest.fixture
def category_factory(session):
    def _create_category(
        name,
        is_active=True
    ):
        category = Category(name=name, is_active=is_active)
        session.add(category)
        session.commit()
        return category
    return _create_category