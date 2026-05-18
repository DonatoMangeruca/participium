import pytest
from types import SimpleNamespace
from unittest.mock import Mock
from participium.core.exceptions import NotFoundError, ValidationError
from participium.models.enums import Role
from participium.repositories.category_repository import CategoryRepository
from participium.repositories.notification_repository import NotificationRepository
from participium.repositories.token_repository import TokenRepository
from participium.repositories.user_repository import UserRepository
from participium.services.storage_service import StorageService
from participium.services.user_service import UserService


def make_user(id, username, first_name, last_name, email, password_hash, role, category_id, is_active, is_email_verified, email_notifications_enabled, profile_picture_path,):
    return SimpleNamespace(
        id=id,
        username=username,
        first_name=first_name,
        last_name=last_name,
        email=email,
        password_hash=password_hash,
        role=role,
        category_id=category_id,
        is_active=is_active,
        is_email_verified=is_email_verified,
        email_notifications_enabled=email_notifications_enabled,
        profile_picture_path=profile_picture_path,
    )


def make_category(id, name, is_active):
    return SimpleNamespace(
        id=id,
        name=name,
        is_active=is_active,
    )


DEFAULT_USER_1 = make_user(
    id=1,
    username="rebecca",
    first_name="Rebecca",
    last_name="Laurenti",
    email="rebecca@test.com",
    password_hash="hashed-password",
    role=Role.CITIZEN,
    category_id=None,
    is_active=True,
    is_email_verified=False,
    email_notifications_enabled=True,
    profile_picture_path=None,
)

DEFAULT_USER_2 = make_user(
    id=2,
    username="laura",
    first_name="Laura",
    last_name="Rossi",
    email="laura@test.com",
    password_hash="hashed-password",
    role=Role.CITIZEN,
    category_id=None,
    is_active=True,
    is_email_verified=False,
    email_notifications_enabled=True,
    profile_picture_path=None,
)


@pytest.fixture
def session():
    return Mock()


@pytest.fixture
def user_repository():
    return Mock(spec=UserRepository)


@pytest.fixture
def category_repository():
    return Mock(spec=CategoryRepository)


@pytest.fixture
def token_repository():
    return Mock(spec=TokenRepository)


@pytest.fixture
def notification_repository():
    return Mock(spec=NotificationRepository)


@pytest.fixture
def storage_service():
    return Mock(spec=StorageService)


@pytest.fixture
def service(
    session,
    user_repository,
    category_repository,
    token_repository,
    notification_repository,
    storage_service,
):
    return UserService(
        session=session,
        user_repository=user_repository,
        category_repository=category_repository,
        token_repository=token_repository,
        notification_repository=notification_repository,
        storage_service=storage_service,
    )

def test_get_user_returns_user_when_found(service, user_repository):
    user_repository.get_by_id.return_value = DEFAULT_USER_1

    result = service.get_user(1)

    assert result is DEFAULT_USER_1


def test_get_user_raises_not_found_when_user_does_not_exist(
    service,
    user_repository,
):
    user_repository.get_by_id.return_value = None
    user_id = 1

    with pytest.raises(NotFoundError, match="User not found"):
        service.get_user(user_id)


def test_update_profile(service, user_repository):
    user = make_user(
        id=1,
        username="rebecca",
        first_name="Rebecca",
        last_name="Laurenti",
        email="rebecca@test.com",
        password_hash="hashed-password",
        role=Role.CITIZEN,
        category_id=None,
        is_active=True,
        is_email_verified=False,
        email_notifications_enabled=True,
        profile_picture_path=None,
    )

    user_repository.get_by_username.return_value = None

    result = service.update_profile(
        user=user,
        username=" rebecca_new ",
        first_name=" Rebecca ",
        last_name=" Updated ",
        email_notifications_enabled=False,
    )

    assert result is user
    assert user.username == "rebecca_new"
    assert user.first_name == "Rebecca"
    assert user.last_name == "Updated"
    assert user.email_notifications_enabled is False


def test_update_profile_raises_exception_if_username_already_exists(
    service,
    user_repository,
):
    user = DEFAULT_USER_1

    user_repository.get_by_username.return_value = DEFAULT_USER_2

    with pytest.raises(ValidationError, match="Username already in use"):
        service.update_profile(
            user=user,
            username="laura",
        )


def test_update_profile_saves_profile_picture(
    service,
    storage_service,
):
    user = make_user(
        id=1,
        username="rebecca",
        first_name="Rebecca",
        last_name="Laurenti",
        email="rebecca@test.com",
        password_hash="hashed-password",
        role=Role.CITIZEN,
        category_id=None,
        is_active=True,
        is_email_verified=False,
        email_notifications_enabled=True,
        profile_picture_path=None,
    )

    profile_picture = SimpleNamespace(filename="avatar.png")
    storage_service.save.return_value = "uploads/avatar.png"

    result = service.update_profile(
        user=user,
        profile_picture=profile_picture,
    )

    assert result is user
    assert user.profile_picture_path == "uploads/avatar.png"


def test_delete_account_anonymizes_user_data(service, session, notification_repository, token_repository,):
    user = DEFAULT_USER_1

    report = SimpleNamespace(reporter_id=1, is_anonymous=False)
    follower = SimpleNamespace(user_id=1)
    message = SimpleNamespace(sender_id=1, recipient_id=1)
    history = SimpleNamespace(changed_by_id=1)

    session.scalars.side_effect = [
        [report],
        [follower],
        [message],
        [history],
    ]

    notification_repository.list_for_user.return_value = []
    token_repository.list_for_user.return_value = []

    result = service.delete_account(user)

    assert result is None
    assert report.reporter_id is None
    assert report.is_anonymous is True
    assert message.sender_id is None
    assert message.recipient_id is None
    assert history.changed_by_id is None



def test_list_users_returns_all_users(service, user_repository):
    users = [
        DEFAULT_USER_1,
        DEFAULT_USER_2,
    ]

    user_repository.list_all.return_value = users

    result = service.list_users()

    assert result == users


def test_create_user_creates_citizen(service, user_repository):
    payload = {
        "username": " rebecca ",
        "first_name": " Rebecca ",
        "last_name": "Laurenti",
        "email": "REBECCA@TEST.COM ",
        "password": "secret",
        "role": Role.CITIZEN.value,
    }

    user_repository.get_by_username.return_value = None
    user_repository.get_by_email.return_value = None

    user = service.create_user(payload)

    assert user.username == "rebecca"
    assert user.first_name == "Rebecca"
    assert user.last_name == "Laurenti"
    assert user.email == "rebecca@test.com"
    assert user.role == Role.CITIZEN
    assert user.category_id is None
    assert user.is_active is True
    assert user.is_email_verified is True
    assert user.email_notifications_enabled is True


def test_create_user_raises_if_required_field_is_missing(service):
    payload = {
        "username": "",
        "first_name": "Rebecca",
        "last_name": "Laurenti",
        "email": "rebecca@test.com",
        "password": "secret",
        "role": Role.CITIZEN.value,
    }

    with pytest.raises(ValidationError, match="Missing required fields: username"):
        service.create_user(payload)


def test_create_user_raises_if_username_already_exists(
    service,
    user_repository,
):
    payload = {
        "username": "rebecca",
        "first_name": "Rebecca",
        "last_name": "Laurenti",
        "email": "rebecca@test.com",
        "password": "secret",
        "role": Role.CITIZEN.value,
    }

    user_repository.get_by_username.return_value = DEFAULT_USER_1

    with pytest.raises(ValidationError, match="Username already in use"):
        service.create_user(payload)


def test_create_user_raises_if_email_already_exists(
    service,
    user_repository,
):
    payload = {
        "username": "rebecca",
        "first_name": "Rebecca",
        "last_name": "Laurenti",
        "email": "rebecca@test.com",
        "password": "secret",
        "role": Role.CITIZEN.value,
    }

    user_repository.get_by_username.return_value = None
    user_repository.get_by_email.return_value = DEFAULT_USER_1

    with pytest.raises(ValidationError, match="Email already in use"):
        service.create_user(payload)


def test_create_user_creates_operator_with_category(
    service,
    user_repository,
    category_repository,
):
    payload = {
        "username": "laura",
        "first_name": "Laura",
        "last_name": "Rossi",
        "email": "laura@test.com",
        "password": "secret",
        "role": Role.OPERATOR.value,
        "category_id": 10,
    }

    category = make_category(
        id=10,
        name="Road",
        is_active=True,
    )

    user_repository.get_by_username.return_value = None
    user_repository.get_by_email.return_value = None
    category_repository.get_by_id.return_value = category

    user = service.create_user(payload)

    assert user.username == "laura"
    assert user.first_name == "Laura"
    assert user.last_name == "Rossi"
    assert user.email == "laura@test.com"
    assert user.role == Role.OPERATOR
    assert user.category_id == 10


def test_create_user_raises_if_operator_has_no_category(
    service,
    user_repository,
):
    payload = {
        "username": "laura",
        "first_name": "Laura",
        "last_name": "Rossi",
        "email": "laura@test.com",
        "password": "secret",
        "role": Role.OPERATOR.value,
    }

    user_repository.get_by_username.return_value = None
    user_repository.get_by_email.return_value = None

    with pytest.raises(ValidationError, match="Operator category is required"):
        service.create_user(payload)


def test_create_user_raises_if_role_is_invalid(
    service,
    user_repository,
):
    payload = {
        "username": "rebecca",
        "first_name": "Rebecca",
        "last_name": "Laurenti",
        "email": "rebecca@test.com",
        "password": "secret",
        "role": "invalid-role",
    }

    user_repository.get_by_username.return_value = None
    user_repository.get_by_email.return_value = None

    with pytest.raises(ValidationError, match="Invalid user role"):
        service.create_user(payload)


# update_user


def test_update_user_updates_basic_fields(
    service,
    user_repository,
):
    user = make_user(
        id=1,
        username="rebecca",
        first_name="Rebecca",
        last_name="Laurenti",
        email="rebecca@test.com",
        password_hash="hashed-password",
        role=Role.CITIZEN,
        category_id=None,
        is_active=True,
        is_email_verified=False,
        email_notifications_enabled=True,
        profile_picture_path=None,
    )

    user_repository.get_by_id.return_value = user
    user_repository.get_by_username.return_value = None
    user_repository.get_by_email.return_value = None

    result = service.update_user(
        user_id=1,
        payload={
            "username": " rebecca_updated ",
            "first_name": " Rebecca ",
            "last_name": " Updated ",
            "email": "rebecca.updated@test.com ",
            "is_active": False,
            "email_notifications_enabled": False,
        },
    )

    assert result is user
    assert user.username == "rebecca_updated"
    assert user.first_name == "Rebecca"
    assert user.last_name == "Updated"
    assert user.email == "rebecca.updated@test.com"
    assert user.is_active is False
    assert user.email_notifications_enabled is False


def test_update_user_raises_if_username_already_exists(
    service,
    user_repository,
):
    user = DEFAULT_USER_1

    user_repository.get_by_id.return_value = user
    user_repository.get_by_username.return_value = DEFAULT_USER_2

    with pytest.raises(ValidationError, match="Username already in use"):
        service.update_user(
            user_id=1,
            payload={"username": "laura"},
        )


def test_update_user_raises_if_email_already_exists(
    service,
    user_repository,
):
    user = DEFAULT_USER_1

    user_repository.get_by_id.return_value = user
    user_repository.get_by_email.return_value = DEFAULT_USER_2

    with pytest.raises(ValidationError, match="Email already in use"):
        service.update_user(
            user_id=1,
            payload={"email": "laura@test.com"},
        )


def test_update_user_sets_operator_category(
    service,
    user_repository,
    category_repository,
):
    user = make_user(
        id=1,
        username="rebecca",
        first_name="Rebecca",
        last_name="Di Quinzio",
        email="rebecca@test.com",
        password_hash="hashed-password",
        role=Role.CITIZEN,
        category_id=None,
        is_active=True,
        is_email_verified=False,
        email_notifications_enabled=True,
        profile_picture_path=None,
    )

    category = make_category(
        id=5,
        name="Road",
        is_active=True,
    )

    user_repository.get_by_id.return_value = user
    category_repository.get_by_id.return_value = category

    result = service.update_user(
        user_id=1,
        payload={
            "role": Role.OPERATOR.value,
            "category_id": 5,
        },
    )

    assert result is user
    assert user.role == Role.OPERATOR
    assert user.category_id == 5


def test_update_user_removes_category_when_role_is_not_operator(
    service,
    user_repository,
):
    user = make_user(
        id=1,
        username="rebecca",
        first_name="Rebecca",
        last_name="Laurenti",
        email="rebecca@test.com",
        password_hash="hashed-password",
        role=Role.OPERATOR,
        category_id=5,
        is_active=True,
        is_email_verified=False,
        email_notifications_enabled=True,
        profile_picture_path=None,
    )

    user_repository.get_by_id.return_value = user

    result = service.update_user(
        user_id=1,
        payload={
            "role": Role.CITIZEN.value,
        },
    )

    assert result is user
    assert user.role == Role.CITIZEN
    assert user.category_id is None


# _parse_role


def test_parse_role_returns_role_when_valid():
    result = UserService._parse_role(Role.CITIZEN.value)

    assert result == Role.CITIZEN


def test_parse_role_raises_when_invalid():
    with pytest.raises(ValidationError, match="Invalid user role"):
        UserService._parse_role("invalid-role")


# _resolve_operator_category


def test_resolve_operator_category_returns_none_for_non_operator(
    service,
):
    result = service._resolve_operator_category(
        role=Role.CITIZEN,
        category_id_value=1,
    )

    assert result is None


def test_resolve_operator_category_returns_category_for_operator(
    service,
    category_repository,
):
    category = make_category(
        id=1,
        name="Road",
        is_active=True,
    )

    category_repository.get_by_id.return_value = category

    result = service._resolve_operator_category(
        role=Role.OPERATOR,
        category_id_value=1,
    )

    assert result is category


def test_resolve_operator_category_raises_if_missing(service):
    with pytest.raises(ValidationError, match="Operator category is required"):
        service._resolve_operator_category(
            role=Role.OPERATOR,
            category_id_value=None,
        )


def test_resolve_operator_category_raises_if_category_is_inactive(
    service,
    category_repository,
):
    inactive_category = make_category(
        id=1,
        name="Road",
        is_active=False,
    )

    category_repository.get_by_id.return_value = inactive_category

    with pytest.raises(ValidationError, match="A valid active category is required"):
        service._resolve_operator_category(
            role=Role.OPERATOR,
            category_id_value=1,
        )