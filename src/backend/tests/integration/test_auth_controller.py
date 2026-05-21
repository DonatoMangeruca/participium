from __future__ import annotations

import pytest
from unittest.mock import MagicMock
from datetime import timedelta

from participium.database import close_connection, create_all, get_session, open_connection
from participium.models.user import User
from participium.models.token import EmailVerificationToken
from participium.models.enums import Role
from participium.repositories.user_repository import UserRepository
from participium.repositories.token_repository import TokenRepository
from participium.services.auth_service import AuthService
from participium.controllers.auth_controller import AuthController
from participium.core.exceptions import AuthenticationError, ValidationError
from participium.core.utils import utcnow
from participium.core.security import hash_password

@pytest.fixture
def db_session(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite+pysqlite:///:memory:")
    open_connection()
    create_all()
    session = get_session()
    yield session
    close_connection()

@pytest.fixture
def auth_controller(db_session):
    user_repo = UserRepository(db_session)
    token_repo = TokenRepository(db_session)
    mock_email_gateway = MagicMock()
    
    auth_service = AuthService(
        session=db_session,
        user_repository=user_repo,
        token_repository=token_repo,
        email_gateway=mock_email_gateway
    )
    
    return AuthController(auth_service)

@pytest.mark.integration
def test_register_success(auth_controller, db_session):
    payload = {
        "username": "newuser",
        "first_name": "First",
        "last_name": "Last",
        "email": "new@example.com",
        "password": "password123"
    }
    user, verification_url = auth_controller.register(payload, "http://test.com/verify")
    
    assert user.username == "newuser"
    assert user.email == "new@example.com"
    assert user.is_email_verified is False
    assert verification_url is not None
    assert "http://test.com/verify/" in verification_url
    
    # Check persistence
    persisted_user = db_session.get(User, user.id)
    assert persisted_user is not None
    assert len(persisted_user.verification_tokens) == 1

@pytest.mark.integration
def test_register_duplicate_username(auth_controller, db_session):
    existing = User(username="taken", first_name="F", last_name="L", email="e1@ex.com", password_hash="h")
    db_session.add(existing)
    db_session.commit()
    
    payload = {
        "username": "taken",
        "first_name": "First",
        "last_name": "Last",
        "email": "unique@example.com",
        "password": "password123"
    }
    with pytest.raises(ValidationError, match="Username already in use"):
        auth_controller.register(payload)

@pytest.mark.integration
def test_register_duplicate_email(auth_controller, db_session):
    existing = User(username="u1", first_name="F", last_name="L", email="taken@ex.com", password_hash="h")
    db_session.add(existing)
    db_session.commit()
    
    payload = {
        "username": "unique",
        "first_name": "First",
        "last_name": "Last",
        "email": "taken@ex.com",
        "password": "password123"
    }
    with pytest.raises(ValidationError, match="Email already in use"):
        auth_controller.register(payload)

@pytest.mark.integration
def test_verify_email_success(auth_controller, db_session):
    user = User(username="u", first_name="F", last_name="L", email="e@ex.com", password_hash="h", is_email_verified=False)
    db_session.add(user)
    db_session.flush()
    
    token = EmailVerificationToken(user_id=user.id, token="secret", expires_at=utcnow() + timedelta(hours=1))
    db_session.add(token)
    db_session.commit()
    
    verified_user = auth_controller.verify_email("secret")
    assert verified_user.id == user.id
    assert verified_user.is_email_verified is True
    
    db_session.refresh(token)
    assert token.is_used is True

@pytest.mark.integration
def test_verify_email_invalid_token(auth_controller):
    with pytest.raises(ValidationError, match="Verification token is invalid"):
        auth_controller.verify_email("wrong")

@pytest.mark.integration
def test_verify_email_expired(auth_controller, db_session):
    user = User(username="u", first_name="F", last_name="L", email="e@ex.com", password_hash="h")
    db_session.add(user)
    db_session.flush()
    
    token = EmailVerificationToken(user_id=user.id, token="expired", expires_at=utcnow() - timedelta(hours=1))
    db_session.add(token)
    db_session.commit()
    
    with pytest.raises(ValidationError, match="Verification token has expired"):
        auth_controller.verify_email("expired")

@pytest.mark.integration
def test_login_success(auth_controller, db_session):
    password = "secret_password"
    user = User(
        username="loginuser",
        first_name="F",
        last_name="L",
        email="login@ex.com",
        password_hash=hash_password(password),
        is_email_verified=True,
        is_active=True
    )
    db_session.add(user)
    db_session.commit()
    
    logged_in = auth_controller.login("loginuser", password)
    assert logged_in.id == user.id
    
    logged_in_email = auth_controller.login("login@ex.com", password)
    assert logged_in_email.id == user.id

@pytest.mark.integration
def test_login_invalid_credentials(auth_controller, db_session):
    user = User(username="u", first_name="F", last_name="L", email="e@ex.com", password_hash=hash_password("correct"), is_email_verified=True)
    db_session.add(user)
    db_session.commit()
    
    with pytest.raises(AuthenticationError, match="Invalid credentials"):
        auth_controller.login("u", "wrong")
        
    with pytest.raises(AuthenticationError, match="Invalid credentials"):
        auth_controller.login("ghost", "correct")

@pytest.mark.integration
def test_login_not_verified(auth_controller, db_session):
    user = User(username="u", first_name="F", last_name="L", email="e@ex.com", password_hash=hash_password("p"), is_email_verified=False)
    db_session.add(user)
    db_session.commit()
    
    with pytest.raises(AuthenticationError, match="Email verification is required"):
        auth_controller.login("u", "p")

@pytest.mark.integration
def test_login_inactive(auth_controller, db_session):
    user = User(username="u", first_name="F", last_name="L", email="e@ex.com", password_hash=hash_password("p"), is_email_verified=True, is_active=False)
    db_session.add(user)
    db_session.commit()
    
    with pytest.raises(AuthenticationError, match="Invalid credentials"):
        auth_controller.login("u", "p")
