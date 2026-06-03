import pytest
from participium.core.auth import login_user, login_required, roles_required, current_user, logout_user
from flask.sessions import SessionMixin
from flask import request, current_app, session, g
from unittest.mock import Mock, patch
from participium.models.user import User
from participium.models.enums import Role
from participium.core.exceptions import AuthenticationError, AuthorizationError
from typing import Callable
from participium.app import create_app
from participium.config import Settings

CITIZEN_ID = 1
OPERATOR_ID = 2
ADMIN_ID = 3

CITIZEN_USER = User(id=CITIZEN_ID, role=Role.CITIZEN)
OPERATOR_USER = User(id=OPERATOR_ID, role=Role.OPERATOR)
ADMIN_USER = User(id=ADMIN_ID, role=Role.ADMIN)

@pytest.fixture
def app():
    with patch("participium.app.open_connection"):
        settings = Settings.from_env()
        settings.auto_init_db = False
        app = create_app(settings)
        app.config.update({
            "TESTING": True
        })
        return app

@pytest.fixture
def client(app):
    return app.test_client()

@pytest.fixture(autouse=True, scope="function")
def view():
    patcher = patch("typing.Callable", new=Mock(spec=Callable))
    patcher.start()
    yield patcher
    patcher.stop()

@pytest.mark.unit
def test_current_user(client):
    with client:
        g.current_user = CITIZEN_USER
        assert current_user() == CITIZEN_USER

@pytest.mark.unit
def test_login_user_null_user():
    with pytest.raises(Exception):
        login_user(None)

@pytest.mark.unit
def test_login_user(client):
    with client:
        login_user(CITIZEN_USER)
        assert session["user_id"] == CITIZEN_ID

@pytest.mark.unit
def test_logout_user(client):
    with client:
        session["user_id"] = CITIZEN_ID
        logout_user()
        assert "user_id" not in session.keys()
        
@pytest.mark.unit
@patch("participium.core.auth.current_user")
def test_login_required_logged_in(current_user_mock, view, app):
    current_user_mock.return_value = CITIZEN_USER
    decorator = login_required(view)

    with app.test_request_context("/test"):
        decorator(None)

@pytest.mark.unit
@patch("participium.core.auth.current_user")
@patch("participium.core.auth.url_for")
def test_login_required_not_logged_in(url_for_mock, current_user_mock, view, app):
    current_user_mock.return_value = None
    url_for_mock.return_value = "/login"
    decorator = login_required(view)

    with app.test_request_context("/test"):
        response = decorator(None)
        assert response.status_code == 302
        assert response.location.startswith("/login")

@pytest.mark.unit
@patch("participium.core.auth.current_user")
def test_login_required_api_not_logged_in(current_user_mock, view, app):
    current_user_mock.return_value = None
    decorator = login_required(view)

    with app.test_request_context("/api/test"):
        with pytest.raises(AuthenticationError):
            decorator(None)

@pytest.mark.unit
@patch("participium.core.auth.current_user")
def test_roles_required_not_logged_in(current_user_mock, view):
    current_user_mock.return_value = None
    
    wrapper = roles_required(*tuple())
    decorator = wrapper(view)

    with pytest.raises(AuthenticationError):
        decorator(None)

REQUIRED_ROLES = (Role.OPERATOR, Role.ADMIN)

@pytest.mark.unit
@patch("participium.core.auth.current_user")
def test_roles_required_invalid_roles(current_user_mock, view):
    current_user_mock.return_value = CITIZEN_USER

    wrapper = roles_required(*REQUIRED_ROLES)
    decorator = wrapper(view)
    
    with pytest.raises(AuthorizationError):
        decorator(None)

@pytest.mark.unit
@patch("participium.core.auth.current_user")
@pytest.mark.parametrize(
    ["user"],
    [
        [OPERATOR_USER], [ADMIN_USER]
    ]
)
def test_roles_required_valid_roles(current_user_mock, view, user):
    current_user_mock.return_value = user

    wrapper = roles_required(*REQUIRED_ROLES)
    decorator = wrapper(view)

    decorator(None)