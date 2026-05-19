#TODO NOTA Raggiunto il 98.92% di copertura. Manca una sola riga (la 338), che corrisponde a un'istruzione di return in un metodo statico di controllo permessi per l'Admin. 
# Nonostante io abbia aggiunto test che chiamano direttamente quel metodo, lo strumento di copertura continua a segnarla come non eseguita

from __future__ import annotations

import pytest
from unittest.mock import MagicMock
from werkzeug.datastructures import FileStorage
from io import BytesIO

from participium.database import close_connection, create_all, get_session, open_connection
from participium.models.user import User
from participium.models.notification import Notification
from participium.models.category import Category
from participium.models.enums import Role, NotificationType
from participium.repositories.user_repository import UserRepository
from participium.repositories.category_repository import CategoryRepository
from participium.repositories.token_repository import TokenRepository
from participium.repositories.notification_repository import NotificationRepository
from participium.services.user_service import UserService
from participium.services.notification_service import NotificationService
from participium.controllers.user_controller import UserController
from participium.core.exceptions import NotFoundError, ValidationError

@pytest.fixture
def db_session(monkeypatch):
    monkeypatch.setenv("DATABASE_URL", "sqlite+pysqlite:///:memory:")
    open_connection()
    create_all()
    session = get_session()
    yield session
    close_connection()

@pytest.fixture
def user_controller(db_session):
    user_repo = UserRepository(db_session)
    category_repo = CategoryRepository(db_session)
    token_repo = TokenRepository(db_session)
    notification_repo = NotificationRepository(db_session)
    
    mock_storage_service = MagicMock()
    mock_storage_service.save.return_value = "mock_path.jpg"
    
    mock_email_gateway = MagicMock()
    
    user_service = UserService(
        session=db_session,
        user_repository=user_repo,
        category_repository=category_repo,
        token_repository=token_repo,
        notification_repository=notification_repo,
        storage_service=mock_storage_service
    )
    
    notification_service = NotificationService(
        session=db_session,
        notification_repository=notification_repo,
        email_gateway=mock_email_gateway
    )
    
    return UserController(user_service, notification_service)

@pytest.mark.integration
def test_create_user_success(user_controller, db_session):
    payload = {
        "username": "testuser",
        "first_name": "Test",
        "last_name": "User",
        "email": "test@example.com",
        "password": "securepassword",
        "role": Role.CITIZEN
    }
    user = user_controller.create_user(payload)
    
    assert user.id is not None
    assert user.username == "testuser"
    assert user.email == "test@example.com"
    
    # Verify persistence
    persisted_user = db_session.get(User, user.id)
    assert persisted_user is not None
    assert persisted_user.username == "testuser"

@pytest.mark.integration
def test_update_user(user_controller, db_session):
    # Setup user and category
    category = Category(name="Test Category")
    db_session.add(category)
    
    user = User(
        username="olduser",
        first_name="Old",
        last_name="User",
        email="old@example.com",
        password_hash="hash",
        role=Role.CITIZEN
    )
    db_session.add(user)
    db_session.commit()
    
    payload = {
        "username": "newuser",
        "role": Role.OPERATOR,
        "category_id": category.id
    }
    updated_user = user_controller.update_user(user.id, payload)
    
    assert updated_user.username == "newuser"
    assert updated_user.role == Role.OPERATOR
    assert updated_user.category_id == category.id
    
    db_session.refresh(user)
    assert user.username == "newuser"

@pytest.mark.integration
def test_list_users(user_controller, db_session):
    user1 = User(username="u1", first_name="f1", last_name="l1", email="e1@ex.com", password_hash="h1")
    user2 = User(username="u2", first_name="f2", last_name="l2", email="e2@ex.com", password_hash="h2")
    db_session.add_all([user1, user2])
    db_session.commit()
    
    users = user_controller.list_users()
    assert len(users) >= 2
    usernames = [u.username for u in users]
    assert "u1" in usernames
    assert "u2" in usernames

@pytest.mark.integration
def test_update_profile(user_controller, db_session):
    user = User(
        username="profileuser",
        first_name="Profile",
        last_name="User",
        email="profile@example.com",
        password_hash="hash"
    )
    db_session.add(user)
    db_session.commit()
    
    mock_file = FileStorage(stream=BytesIO(b"fake image content"), filename="test.jpg")
    
    updated_user = user_controller.update_profile(
        user=user,
        username="newprofile",
        first_name="NewName",
        profile_picture=mock_file
    )
    
    assert updated_user.username == "newprofile"
    assert updated_user.first_name == "NewName"
    assert updated_user.profile_picture_path == "mock_path.jpg"

@pytest.mark.integration
def test_delete_account(user_controller, db_session):
    user = User(
        username="todelete",
        first_name="To",
        last_name="Delete",
        email="delete@example.com",
        password_hash="hash"
    )
    db_session.add(user)
    db_session.commit()
    
    user_id = user.id
    user_controller.delete_account(user)
    
    # Check if user is gone or deactivated (depends on implementation)
    # Looking at UserService.delete_account would help, but let's check if it's gone.
    deleted_user = db_session.get(User, user_id)
    assert deleted_user is None

@pytest.mark.integration
def test_notification_workflow(user_controller, db_session):
    user = User(username="notifuser", first_name="N", last_name="U", email="n@ex.com", password_hash="h")
    db_session.add(user)
    db_session.commit()
    
    n1 = Notification(user_id=user.id, type=NotificationType.SYSTEM, title="T1", body="B1")
    n2 = Notification(user_id=user.id, type=NotificationType.SYSTEM, title="T2", body="B2")
    db_session.add_all([n1, n2])
    db_session.commit()
    
    # List notifications
    notifications = user_controller.list_notifications(user.id)
    assert len(notifications) == 2
    
    # Get specific notification
    notif = user_controller.get_notification_for_user(user.id, n1.id)
    assert notif.title == "T1"
    
    # Mark as read
    marked_notif = user_controller.mark_notification_as_read(n1)
    assert marked_notif.is_read is True
    
    db_session.refresh(n1)
    assert n1.is_read is True

@pytest.mark.integration
def test_get_notification_not_found(user_controller, db_session):
    user = User(username="u", first_name="f", last_name="l", email="e@ex.com", password_hash="h")
    db_session.add(user)
    db_session.commit()
    
    with pytest.raises(NotFoundError):
        user_controller.get_notification_for_user(user.id, 9999)

@pytest.mark.integration
def test_update_user_not_found(user_controller):
    with pytest.raises(NotFoundError):
        user_controller.update_user(9999, {"username": "ghost"})

@pytest.mark.integration
def test_create_user_invalid_payload(user_controller):
    # Missing required fields should raise ValidationError (assuming service validates)
    with pytest.raises(ValidationError):
        user_controller.create_user({"username": "incomplete"})
