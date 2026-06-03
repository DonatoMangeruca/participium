import pytest
from types import SimpleNamespace
from unittest.mock import Mock

from participium.controllers.user_controller import UserController


USER_ID = 7
NOTIFICATION_ID = 44


@pytest.fixture
def user_service():
    return Mock()


@pytest.fixture
def notification_service():
    return Mock()


@pytest.fixture
def controller(user_service, notification_service):
    return UserController(user_service, notification_service)


def make_user(user_id=USER_ID):
    return SimpleNamespace(id=user_id)


def make_notification(notification_id=NOTIFICATION_ID):
    return SimpleNamespace(id=notification_id)

@pytest.mark.unit
def test_init_sets_services(user_service, notification_service):
    controller = UserController(user_service, notification_service)

    assert controller.user_service == user_service
    assert controller.notification_service == notification_service

@pytest.mark.unit
def test_update_profile_delegates_to_user_service(controller, user_service):
    user = make_user()
    updated_user = make_user()
    profile_picture = Mock()
    user_service.update_profile.return_value = updated_user

    result = controller.update_profile(
        user=user,
        username="new_username",
        first_name="Mario",
        last_name="Rossi",
        email_notifications_enabled=True,
        profile_picture=profile_picture,
    )

    user_service.update_profile.assert_called_once_with(
        user=user,
        username="new_username",
        first_name="Mario",
        last_name="Rossi",
        email_notifications_enabled=True,
        profile_picture=profile_picture,
    )
    assert result == updated_user

@pytest.mark.unit
def test_update_profile_delegates_to_user_service_with_defaults(controller, user_service):
    user = make_user()
    updated_user = make_user()
    user_service.update_profile.return_value = updated_user

    # Chiamata passando solo il parametro obbligatorio
    result = controller.update_profile(user=user)

    # Verifica che il service riceva i default (None) per gli altri parametri
    user_service.update_profile.assert_called_once_with(
        user=user,
        username=None,
        first_name=None,
        last_name=None,
        email_notifications_enabled=None,
        profile_picture=None,
    )
    assert result == updated_user

@pytest.mark.unit
def test_delete_account_delegates_to_user_service(controller, user_service):
    user = make_user()

    controller.delete_account(user)

    user_service.delete_account.assert_called_once_with(user)

@pytest.mark.unit
def test_list_users_delegates_to_user_service(controller, user_service):
    users = [make_user()]
    user_service.list_users.return_value = users

    result = controller.list_users()

    user_service.list_users.assert_called_once_with()
    assert result == users

@pytest.mark.unit
def test_create_user_delegates_to_user_service(controller, user_service):
    payload = {"username": "alice"}
    created_user = make_user()
    user_service.create_user.return_value = created_user

    result = controller.create_user(payload)

    user_service.create_user.assert_called_once_with(payload)
    assert result == created_user

@pytest.mark.unit
def test_update_user_delegates_to_user_service(controller, user_service):
    payload = {"first_name": "Alice"}
    updated_user = make_user()
    user_service.update_user.return_value = updated_user

    result = controller.update_user(USER_ID, payload)

    user_service.update_user.assert_called_once_with(USER_ID, payload)
    assert result == updated_user

@pytest.mark.unit
def test_list_notifications_delegates_to_notification_service(controller, notification_service):
    notifications = [make_notification()]
    notification_service.list_notifications.return_value = notifications

    result = controller.list_notifications(USER_ID)

    notification_service.list_notifications.assert_called_once_with(USER_ID)
    assert result == notifications

@pytest.mark.unit
def test_get_notification_for_user_delegates_to_notification_service(
    controller, notification_service
):
    notification = make_notification()
    notification_service.get_user_notification.return_value = notification

    result = controller.get_notification_for_user(USER_ID, NOTIFICATION_ID)

    notification_service.get_user_notification.assert_called_once_with(USER_ID, NOTIFICATION_ID)
    assert result == notification

@pytest.mark.unit
def test_mark_notification_as_read_delegates_to_notification_service(
    controller, notification_service
):
    notification = make_notification()
    notification_service.mark_as_read.return_value = notification

    result = controller.mark_notification_as_read(notification)

    notification_service.mark_as_read.assert_called_once_with(notification)
    assert result == notification
