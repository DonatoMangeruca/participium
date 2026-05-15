import pytest
from types import SimpleNamespace
from unittest.mock import Mock

from participium.controllers.auth_controller import AuthController


TOKEN_VALUE = "token-123"
IDENTIFIER = "user@example.com"
PASSWORD = "secret"
VERIFICATION_URL = "https://example.com/verify"


@pytest.fixture
def auth_service():
	return Mock()


@pytest.fixture
def controller(auth_service):
	return AuthController(auth_service)


def make_user(user_id=1):
	return SimpleNamespace(id=user_id)


def test_init_sets_auth_service(auth_service):
	controller = AuthController(auth_service)

	assert controller.auth_service == auth_service


def test_register_delegates_to_auth_service(controller, auth_service):
	payload = {"email": IDENTIFIER}
	user = make_user()
	auth_service.register_user.return_value = (user, TOKEN_VALUE)

	result = controller.register(payload, verification_base_url=VERIFICATION_URL)

	auth_service.register_user.assert_called_once_with(payload, VERIFICATION_URL)
	assert result == (user, TOKEN_VALUE)


def test_register_delegates_to_auth_service_with_default_url(controller, auth_service):
	payload = {"email": IDENTIFIER}
	user = make_user()
	auth_service.register_user.return_value = (user, None)

	result = controller.register(payload)

	auth_service.register_user.assert_called_once_with(payload, None)
	assert result == (user, None)


def test_verify_email_delegates_to_auth_service(controller, auth_service):
	user = make_user()
	auth_service.verify_email.return_value = user

	result = controller.verify_email(TOKEN_VALUE)

	auth_service.verify_email.assert_called_once_with(TOKEN_VALUE)
	assert result == user


def test_login_delegates_to_auth_service(controller, auth_service):
	user = make_user()
	auth_service.authenticate.return_value = user

	result = controller.login(IDENTIFIER, PASSWORD)

	auth_service.authenticate.assert_called_once_with(IDENTIFIER, PASSWORD)
	assert result == user
