import pytest
from unittest.mock import Mock

from participium.core.exceptions import NotFoundError, ValidationError
from participium.models.category import Category
from participium.models.enums import Role
from participium.models.user import User
from participium.services.user_service import UserService

from tests.unit.fixtures import session_mock

@pytest.mark.unit
class TestUserService:
    @pytest.fixture
    def user_repository(self):
        return Mock()

    @pytest.fixture
    def category_repository(self):
        return Mock()

    @pytest.fixture
    def token_repository(self):
        return Mock()

    @pytest.fixture
    def notification_repository(self):
        return Mock()

    @pytest.fixture
    def storage_service(self):
        return Mock()

    @pytest.fixture
    def service(
        self,
        session_mock,
        user_repository,
        category_repository,
        token_repository,
        notification_repository,
        storage_service,
    ):
        return UserService(
            session=session_mock,
            user_repository=user_repository,
            category_repository=category_repository,
            token_repository=token_repository,
            notification_repository=notification_repository,
            storage_service=storage_service,
        )

    @pytest.mark.parametrize(
        ("user", "expected_exception"),
        [
            (
                User(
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
                ),
                None,
            ),
            (
                None,
                NotFoundError,
            ),
        ],
    )
    def test_get_user(
        self,
        service,
        user_repository,
        user,
        expected_exception,
    ):
        user_repository.get_by_id.return_value = user

        if expected_exception:
            with pytest.raises(expected_exception):
                service.get_user(1)
            return

        result = service.get_user(1)

        assert result is user

    def test_update_profile(
        self,
        service,
        user_repository,
    ):
        user = User(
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

    def test_update_profile_username_exists(
        self,
        service,
        user_repository,
    ):
        user_repository.get_by_username.return_value = User(
            id=2,
            username="laura",
        )

        with pytest.raises(ValidationError, match="Username already in use"):
            service.update_profile(
                user=User(id=1, username="rebecca"),
                username="laura",
            )

    def test_update_profile_saves_profile_picture(
        self,
        service,
        storage_service,
    ):
        user = User(
            id=1,
            username="rebecca",
            first_name="Rebecca",
            last_name="Laurenti",
        )

        storage_service.save.return_value = "uploads/avatar.png"

        profile_picture = Mock(filename="avatar.png")

        result = service.update_profile(
            user=user,
            profile_picture=profile_picture,
        )

        assert result is user
        assert user.profile_picture_path == "uploads/avatar.png"

    def test_list_users(
        self,
        service,
        user_repository,
    ):
        users = [
            User(id=1, username="rebecca"),
            User(id=2, username="laura"),
        ]

        user_repository.list_all.return_value = users

        result = service.list_users()

        assert result == users

    def test_create_user_required_fields_missing(self, service):
        with pytest.raises(ValidationError, match="Missing required fields"):
            service.create_user(
                {
                    "username": "",
                    "first_name": "Rebecca",
                    "last_name": "Laurenti",
                    "email": "rebecca@test.com",
                    "password": "secret",
                    "role": Role.CITIZEN.value,
                }
            )

    def test_create_user_username_exists(
        self,
        service,
        user_repository,
    ):
        user_repository.get_by_username.return_value = User(id=1, username="rebecca")

        with pytest.raises(ValidationError, match="Username already in use"):
            service.create_user(
                {
                    "username": "rebecca",
                    "first_name": "Rebecca",
                    "last_name": "Laurenti",
                    "email": "rebecca@test.com",
                    "password": "secret",
                    "role": Role.CITIZEN.value,
                }
            )

    def test_create_user_email_exists(
        self,
        service,
        user_repository,
    ):
        user_repository.get_by_username.return_value = None
        user_repository.get_by_email.return_value = User(id=1, email="rebecca@test.com")

        with pytest.raises(ValidationError, match="Email already in use"):
            service.create_user(
                {
                    "username": "rebecca",
                    "first_name": "Rebecca",
                    "last_name": "Laurenti",
                    "email": "rebecca@test.com",
                    "password": "secret",
                    "role": Role.CITIZEN.value,
                }
            )

    def test_create_user_operator_requires_category(
        self,
        service,
        user_repository,
    ):
        user_repository.get_by_username.return_value = None
        user_repository.get_by_email.return_value = None

        with pytest.raises(ValidationError, match="Operator category is required"):
            service.create_user(
                {
                    "username": "laura",
                    "first_name": "Laura",
                    "last_name": "Rossi",
                    "email": "laura@test.com",
                    "password": "secret",
                    "role": Role.OPERATOR.value,
                }
            )

    def test_create_user_invalid_role(
        self,
        service,
        user_repository,
    ):
        user_repository.get_by_username.return_value = None
        user_repository.get_by_email.return_value = None

        with pytest.raises(ValidationError, match="Invalid user role"):
            service.create_user(
                {
                    "username": "rebecca",
                    "first_name": "Rebecca",
                    "last_name": "Laurenti",
                    "email": "rebecca@test.com",
                    "password": "secret",
                    "role": "invalid-role",
                }
            )

    def test_update_user(
        self,
        service,
        user_repository,
    ):
        user = User(id=1, username="rebecca", role=Role.CITIZEN)

        user_repository.get_by_id.return_value = user
        user_repository.get_by_username.return_value = None
        user_repository.get_by_email.return_value = None

        result = service.update_user(
            user_id=1,
            payload={
                "username": "rebecca_updated",
                "first_name": "Rebecca",
                "last_name": "Updated",
                "email": "rebecca.updated@test.com",
                "is_active": False,
                "email_notifications_enabled": False,
            },
        )

        assert result is user

    def test_update_user_username_exists(
        self,
        service,
        user_repository,
    ):
        user_repository.get_by_id.return_value = User(id=1)
        user_repository.get_by_username.return_value = User(id=2)

        with pytest.raises(ValidationError, match="Username already in use"):
            service.update_user(
                user_id=1,
                payload={"username": "laura"},
            )

    def test_update_user_email_exists(
        self,
        service,
        user_repository,
    ):
        user_repository.get_by_id.return_value = User(id=1)
        user_repository.get_by_email.return_value = User(id=2)

        with pytest.raises(ValidationError, match="Email already in use"):
            service.update_user(
                user_id=1,
                payload={"email": "laura@test.com"},
            )

    def test_parse_role_valid(self):
        assert UserService._parse_role(Role.CITIZEN.value) == Role.CITIZEN

    def test_parse_role_invalid(self):
        with pytest.raises(ValidationError):
            UserService._parse_role("invalid-role")

    def test_resolve_operator_category_non_operator(self, service):
        assert (
            service._resolve_operator_category(
                role=Role.CITIZEN,
                category_id_value=1,
            )
            is None
        )

    def test_resolve_operator_category_missing(self, service):
        with pytest.raises(ValidationError):
            service._resolve_operator_category(
                role=Role.OPERATOR,
                category_id_value=None,
            )

    def test_resolve_operator_category_inactive(
        self,
        service,
        category_repository,
    ):
        category_repository.get_by_id.return_value = Category(
            id=1,
            name="Road",
            is_active=False,
        )

        with pytest.raises(ValidationError):
            service._resolve_operator_category(
                role=Role.OPERATOR,
                category_id_value=1,
            )