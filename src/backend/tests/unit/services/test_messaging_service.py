import pytest
from types import SimpleNamespace
from unittest.mock import Mock
from tests.unit.fixtures import session_mock

from participium.core.exceptions import AuthorizationError, ValidationError
from participium.models.enums import Role
from participium.models import User, Report, Message
from participium.services.messaging_service import MessagingService
from participium.repositories.report_repository import ReportRepository
from participium.repositories.message_repository import MessageRepository
from participium.services.notification_service import NotificationService

@pytest.mark.unit
class TestMessagingService:
    @pytest.fixture
    def report_repository(self):
        return Mock(spec=ReportRepository)

    @pytest.fixture
    def message_repository(self):
        return Mock(spec=MessageRepository)

    @pytest.fixture
    def notification_service(self):
        return Mock(spec=NotificationService)

    @pytest.fixture
    def service(
        self,
        session_mock,
        report_repository,
        message_repository,
        notification_service
    ):
        return MessagingService(
            session_mock,
            report_repository,
            message_repository,
            notification_service
        )

    USER1 = User(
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
    
    USER2 = User(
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
    
    ADMIN = User(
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

    @pytest.mark.parametrize(
        ["report", "user", "expected_result"],
        [
            [
                Report(
                    id=1,
                    reporter=USER1,
                    reporter_id=USER1.id,
                    category_id=1,
                    status_history=[]
                ),
                None,
                False
            ],
            [
                Report(
                    id=1,
                    reporter=USER1,
                    reporter_id=USER1.id,
                    category_id=1,
                    status_history=[]
                ),
                ADMIN,
                True
            ],
            [
                Report(
                    id=1,
                    reporter=USER1,
                    reporter_id=USER1.id,
                    category_id=10,
                    status_history=[]
                ),
                USER2,
                True
            ],
            [
                Report(
                    id=1,
                    reporter=USER1,
                    reporter_id=USER1.id,
                    category_id=2,
                    status_history=[]
                ),
                USER2,
                False
            ],
            [
                Report(
                    id=1,
                    reporter=USER1,
                    reporter_id=USER1.id,
                    category_id=1,
                    status_history=[]
                ),
                USER1,
                True
            ],
            [
                Report(
                    id=1,
                    reporter=USER2,
                    reporter_id=USER2.id,
                    category_id=1,
                    status_history=[]
                ),
                USER1,
                False
            ],
        ]
    )
    def test_can_access_threads(self, service, report, user, expected_result):
        assert service.can_access_thread(report, user) == expected_result

    @pytest.mark.parametrize(
        ["messages", "user", "report", "expected_messages", "expected_exception"],
        [
            [
                [
                    Message(
                        id=1,
                        report_id=1,
                        sender_id=1,
                        recipient_id=2,
                        body="body",
                        sender=USER1
                    ),
                    Message(
                        id=2,
                        report_id=1,
                        sender_id=2,
                        recipient_id=1,
                        body="body",
                        sender=USER2
                    )
                ],
                USER1,
                Report(
                    id=1,
                    reporter_id=1,
                    reporter=USER1,
                    category_id=10,
                    status_history = []
                ),
                [1, 2],
                None
            ],
            [
                [],
                USER1,
                Report(
                    id=1,
                    reporter_id=2,
                    reporter=USER2,
                    category_id=10,
                    status_history=[]
                ),
                [],
                AuthorizationError
            ]
        ]
    )
    def test_list_messages(
        self, service, message_repository,
        messages, user, report, expected_messages, expected_exception
    ):
        message_repository.list_for_report.return_value = messages
        if expected_exception:
            with pytest.raises(expected_exception):
                service.list_messages(report, user)
        else:
            res = service.list_messages(report, user)
            assert len(res) == len(expected_messages)
            for msg in res:
                assert msg.id in expected_messages

    @pytest.mark.parametrize(
        ["messages", "report", "sender", "expected_recipient_id", "body", "expected_exception"],
        [
            [
                [],
                Report(
                    id=1,
                    reporter_id=1,
                    reporter=USER1,
                    category_id=10,
                    status_history=[]
                ),
                USER2,
                1,
                "msg_body",
                None
            ],
            [
                [
                    Message(
                        id=1,
                        report_id=1,
                        sender_id=2,
                        recipient_id=1,
                        body="operator_msg",
                        sender=USER2
                    )
                ],
                Report(
                    id=1,
                    reporter_id=1,
                    reporter=USER1,
                    category_id=10,
                    status_history=[]
                ),
                USER1,
                2,
                "msg_body",
                None
            ],
            [
                [],
                Report(
                    id=1,
                    reporter_id=2,
                    reporter=USER1,
                    category_id=10,
                    status_history=[]
                ),
                USER2,
                None,
                "",
                ValidationError
            ],
            [
                [],
                Report(
                    id=1,
                    reporter_id=1,
                    reporter=USER1,
                    category_id=10,
                    status_history=[]
                ),
                USER1,
                None,
                "msg_body",
                ValidationError
            ],
        ]
    )
    def test_send_message(
        self, service, message_repository,
        messages, report, sender, expected_recipient_id, body, expected_exception
    ):
        message_repository.list_for_report.return_value = messages
        if expected_exception:
            with pytest.raises(expected_exception):
                service.send_message(
                    report=report,
                    sender=sender,
                    body=body
                )
        else:
            res = service.send_message(
                report=report,
                sender=sender,
                body=body
            )
            assert res.report_id == report.id
            assert res.sender_id == sender.id
            assert res.recipient_id == expected_recipient_id

"""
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
"""