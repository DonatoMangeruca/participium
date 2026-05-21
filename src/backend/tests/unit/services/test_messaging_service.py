import pytest
from types import SimpleNamespace
from unittest.mock import Mock

from participium.core.exceptions import AuthorizationError, ValidationError
from participium.models.enums import Role
from participium.services.messaging_service import MessagingService
from participium.repositories.report_repository import ReportRepository
from participium.repositories.message_repository import MessageRepository
from participium.services.notification_service import NotificationService


def make_user(
    id,
    username,
    first_name,
    last_name,
    email,
    password_hash,
    role,
    category_id,
    is_active,
    is_email_verified,
    email_notifications_enabled,
    profile_picture_path,
):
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


def make_report(
    id,
    reporter_id,
    reporter,
    category_id,
    status_history,
):
    return SimpleNamespace(
        id=id,
        reporter_id=reporter_id,
        reporter=reporter,
        category_id=category_id,
        status_history=status_history,
    )


def make_message(
    id,
    report_id,
    sender_id,
    recipient_id,
    body,
    sender,
):
    return SimpleNamespace(
        id=id,
        report_id=report_id,
        sender_id=sender_id,
        recipient_id=recipient_id,
        body=body,
        sender=sender,
    )


def make_status_event(changed_by):
    return SimpleNamespace(changed_by=changed_by)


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
    role=Role.OPERATOR,
    category_id=10,
    is_active=True,
    is_email_verified=False,
    email_notifications_enabled=True,
    profile_picture_path=None,
)

DEFAULT_ADMIN = make_user(
    id=3,
    username="admin",
    first_name="Admin",
    last_name="User",
    email="admin@test.com",
    password_hash="hashed-password",
    role=Role.ADMIN,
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
def report_repository():
    return Mock(spec = ReportRepository)


@pytest.fixture
def message_repository():
    return Mock(spec = MessageRepository)


@pytest.fixture
def notification_service():
    return Mock(spec = NotificationService)


@pytest.fixture
def service(
    session,
    report_repository,
    message_repository,
    notification_service,
):
    return MessagingService(
        session=session,
        report_repository=report_repository,
        message_repository=message_repository,
        notification_service=notification_service,
    )


def test_can_access_thread_returns_false_if_user_is_none(service):
    report = make_report(
        id=1,
        reporter_id=1,
        reporter=DEFAULT_USER_1,
        category_id=10,
        status_history=[],
    )

    result = service.can_access_thread(report, None)

    assert result is False


def test_can_access_thread_returns_true_for_admin(service):
    report = make_report(
        id=1,
        reporter_id=1,
        reporter=DEFAULT_USER_1,
        category_id=10,
        status_history=[],
    )

    result = service.can_access_thread(report, DEFAULT_ADMIN)

    assert result is True


def test_can_access_thread_returns_true_for_operator_same_category(service):
    report = make_report(
        id=1,
        reporter_id=1,
        reporter=DEFAULT_USER_1,
        category_id=10,
        status_history=[],
    )

    result = service.can_access_thread(report, DEFAULT_USER_2)

    assert result is True


def test_can_access_thread_returns_false_for_operator_different_category(service):
    operator = make_user(
        id=4,
        username="operator",
        first_name="Operator",
        last_name="Different",
        email="operator@test.com",
        password_hash="hashed-password",
        role=Role.OPERATOR,
        category_id=20,
        is_active=True,
        is_email_verified=False,
        email_notifications_enabled=True,
        profile_picture_path=None,
    )

    report = make_report(
        id=1,
        reporter_id=1,
        reporter=DEFAULT_USER_1,
        category_id=10,
        status_history=[],
    )

    result = service.can_access_thread(report, operator)

    assert result is False


def test_can_access_thread_returns_true_for_reporter(service):
    report = make_report(
        id=1,
        reporter_id=1,
        reporter=DEFAULT_USER_1,
        category_id=10,
        status_history=[],
    )

    result = service.can_access_thread(report, DEFAULT_USER_1)

    assert result is True


def test_can_access_thread_returns_false_for_other_citizen(service):
    other_citizen = make_user(
        id=4,
        username="other",
        first_name="Other",
        last_name="Citizen",
        email="other@test.com",
        password_hash="hashed-password",
        role=Role.CITIZEN,
        category_id=None,
        is_active=True,
        is_email_verified=False,
        email_notifications_enabled=True,
        profile_picture_path=None,
    )

    report = make_report(
        id=1,
        reporter_id=1,
        reporter=DEFAULT_USER_1,
        category_id=10,
        status_history=[],
    )

    result = service.can_access_thread(report, other_citizen)

    assert result is False



def test_list_messages_returns_messages_if_user_has_access(
    service,
    message_repository,
):
    report = make_report(
        id=1,
        reporter_id=1,
        reporter=DEFAULT_USER_1,
        category_id=10,
        status_history=[],
    )

    messages = [
        make_message(
            id=1,
            report_id=1,
            sender_id=1,
            recipient_id=2,
            body="Hello",
            sender=DEFAULT_USER_1,
        ),
        make_message(
            id=2,
            report_id=1,
            sender_id=2,
            recipient_id=1,
            body="Hi",
            sender=DEFAULT_USER_2,
        ),
    ]

    message_repository.list_for_report.return_value = messages

    result = service.list_messages(report, DEFAULT_USER_1)

    assert result == messages


def test_list_messages_raises_if_user_has_no_access(service):
    other_user = make_user(
        id=4,
        username="other",
        first_name="Other",
        last_name="Citizen",
        email="other@test.com",
        password_hash="hashed-password",
        role=Role.CITIZEN,
        category_id=None,
        is_active=True,
        is_email_verified=False,
        email_notifications_enabled=True,
        profile_picture_path=None,
    )

    report = make_report(
        id=1,
        reporter_id=1,
        reporter=DEFAULT_USER_1,
        category_id=10,
        status_history=[],
    )

    with pytest.raises(AuthorizationError, match="You do not have access"):
        service.list_messages(report, other_user)


def test_send_message_from_operator_to_reporter_creates_message(
    service,
    message_repository,
):
    report = make_report(
        id=1,
        reporter_id=1,
        reporter=DEFAULT_USER_1,
        category_id=10,
        status_history=[],
    )

    result = service.send_message(
        report=report,
        sender=DEFAULT_USER_2,
        body=" Hello Rebecca ",
    )

    assert result.report_id == 1
    assert result.sender_id == 2
    assert result.recipient_id == 1
    assert result.body == "Hello Rebecca"

    message_repository.add.assert_called_once_with(result)


def test_send_message_from_citizen_to_last_operator_creates_message(
    service,
    message_repository,
):
    report = make_report(
        id=1,
        reporter_id=1,
        reporter=DEFAULT_USER_1,
        category_id=10,
        status_history=[],
    )

    old_message = make_message(
        id=1,
        report_id=1,
        sender_id=2,
        recipient_id=1,
        body="Operator message",
        sender=DEFAULT_USER_2,
    )

    message_repository.list_for_report.return_value = [old_message]

    result = service.send_message(
        report=report,
        sender=DEFAULT_USER_1,
        body=" Thank you ",
    )

    assert result.report_id == 1
    assert result.sender_id == 1
    assert result.recipient_id == 2
    assert result.body == "Thank you"


def test_send_message_from_citizen_to_status_event_operator_creates_message(
    service,
    message_repository,
):
    report = make_report(
        id=1,
        reporter_id=1,
        reporter=DEFAULT_USER_1,
        category_id=10,
        status_history=[
            make_status_event(changed_by=DEFAULT_USER_2),
        ],
    )

    message_repository.list_for_report.return_value = []

    result = service.send_message(
        report=report,
        sender=DEFAULT_USER_1,
        body="Any update?",
    )

    assert result.report_id == 1
    assert result.sender_id == 1
    assert result.recipient_id == 2
    assert result.body == "Any update?"


def test_send_message_raises_if_sender_has_no_access(service):
    other_user = make_user(
        id=4,
        username="other",
        first_name="Other",
        last_name="Citizen",
        email="other@test.com",
        password_hash="hashed-password",
        role=Role.CITIZEN,
        category_id=None,
        is_active=True,
        is_email_verified=False,
        email_notifications_enabled=True,
        profile_picture_path=None,
    )

    report = make_report(
        id=1,
        reporter_id=1,
        reporter=DEFAULT_USER_1,
        category_id=10,
        status_history=[],
    )

    with pytest.raises(AuthorizationError, match="You do not have access"):
        service.send_message(
            report=report,
            sender=other_user,
            body="Hello",
        )


def test_send_message_raises_if_body_is_empty(service):
    report = make_report(
        id=1,
        reporter_id=1,
        reporter=DEFAULT_USER_1,
        category_id=10,
        status_history=[],
    )

    with pytest.raises(ValidationError, match="Message body cannot be empty"):
        service.send_message(
            report=report,
            sender=DEFAULT_USER_1,
            body="   ",
        )


def test_send_message_raises_if_no_recipient_is_available(
    service,
    message_repository,
):
    report = make_report(
        id=1,
        reporter_id=1,
        reporter=DEFAULT_USER_1,
        category_id=10,
        status_history=[],
    )

    message_repository.list_for_report.return_value = []

    with pytest.raises(
        ValidationError,
        match="No recipient available for this conversation yet",
    ):
        service.send_message(
            report=report,
            sender=DEFAULT_USER_1,
            body="Hello",
        )


def test_ensure_access_does_not_raise_if_user_has_access(service):
    report = make_report(
        id=1,
        reporter_id=1,
        reporter=DEFAULT_USER_1,
        category_id=10,
        status_history=[],
    )

    result = service._ensure_access(report, DEFAULT_USER_1)

    assert result is None


def test_ensure_access_raises_if_user_has_no_access(service):
    other_user = make_user(
        id=4,
        username="other",
        first_name="Other",
        last_name="Citizen",
        email="other@test.com",
        password_hash="hashed-password",
        role=Role.CITIZEN,
        category_id=None,
        is_active=True,
        is_email_verified=False,
        email_notifications_enabled=True,
        profile_picture_path=None,
    )

    report = make_report(
        id=1,
        reporter_id=1,
        reporter=DEFAULT_USER_1,
        category_id=10,
        status_history=[],
    )

    with pytest.raises(AuthorizationError, match="You do not have access"):
        service._ensure_access(report, other_user)


# _resolve_recipient


def test_resolve_recipient_returns_reporter_if_sender_is_admin(service):
    report = make_report(
        id=1,
        reporter_id=1,
        reporter=DEFAULT_USER_1,
        category_id=10,
        status_history=[],
    )

    result = service._resolve_recipient(report, DEFAULT_ADMIN)

    assert result is DEFAULT_USER_1


def test_resolve_recipient_returns_reporter_if_sender_is_operator(service):
    report = make_report(
        id=1,
        reporter_id=1,
        reporter=DEFAULT_USER_1,
        category_id=10,
        status_history=[],
    )

    result = service._resolve_recipient(report, DEFAULT_USER_2)

    assert result is DEFAULT_USER_1


def test_resolve_recipient_returns_last_operator_from_messages(
    service,
    message_repository,
):
    first_operator = make_user(
        id=5,
        username="first_operator",
        first_name="First",
        last_name="Operator",
        email="first.operator@test.com",
        password_hash="hashed-password",
        role=Role.OPERATOR,
        category_id=10,
        is_active=True,
        is_email_verified=False,
        email_notifications_enabled=True,
        profile_picture_path=None,
    )

    messages = [
        make_message(
            id=1,
            report_id=1,
            sender_id=5,
            recipient_id=1,
            body="First",
            sender=first_operator,
        ),
        make_message(
            id=2,
            report_id=1,
            sender_id=2,
            recipient_id=1,
            body="Last",
            sender=DEFAULT_USER_2,
        ),
    ]

    report = make_report(
        id=1,
        reporter_id=1,
        reporter=DEFAULT_USER_1,
        category_id=10,
        status_history=[],
    )

    message_repository.list_for_report.return_value = messages

    result = service._resolve_recipient(report, DEFAULT_USER_1)

    assert result is DEFAULT_USER_2


def test_resolve_recipient_returns_operator_from_status_history(
    service,
    message_repository,
):
    report = make_report(
        id=1,
        reporter_id=1,
        reporter=DEFAULT_USER_1,
        category_id=10,
        status_history=[
            make_status_event(changed_by=DEFAULT_USER_2),
        ],
    )

    message_repository.list_for_report.return_value = []

    result = service._resolve_recipient(report, DEFAULT_USER_1)

    assert result is DEFAULT_USER_2


def test_resolve_recipient_returns_none_if_no_recipient_exists(
    service,
    message_repository,
):
    report = make_report(
        id=1,
        reporter_id=1,
        reporter=DEFAULT_USER_1,
        category_id=10,
        status_history=[],
    )

    message_repository.list_for_report.return_value = []

    result = service._resolve_recipient(report, DEFAULT_USER_1)

    assert result is None



def test_sender_name_returns_first_name_and_last_name():
    result = MessagingService._sender_name(DEFAULT_USER_1)

    assert result == "Rebecca Laurenti"


def test_sender_name_returns_username_if_full_name_is_empty():
    user = make_user(
        id=1,
        username="rebecca",
        first_name="",
        last_name="",
        email="rebecca@test.com",
        password_hash="hashed-password",
        role=Role.CITIZEN,
        category_id=None,
        is_active=True,
        is_email_verified=False,
        email_notifications_enabled=True,
        profile_picture_path=None,
    )

    result = MessagingService._sender_name(user)

    assert result == "rebecca"