import pytest
from tests.integration.fixtures import session, user_factory, report_factory, message_factory, category_factory
from participium.repositories.message_repository import MessageRepository
from participium.models.enums import Role
from participium.models.message import Message
from sqlalchemy.exc import IntegrityError

@pytest.mark.integration
class TestMessageRepository:
    @pytest.fixture
    def repository(self, session):
        return MessageRepository(session)

    @pytest.fixture
    def setup_categories(self, category_factory):
        return (
            category_factory("category1"),
            category_factory("category2"),
            category_factory("category3")
        )
    @pytest.fixture
    def setup_users(self, user_factory):
        return (
            user_factory("user1", "user1@mail.com", "first1", "last1"),
            user_factory("user2", "user2@mail.com", "first2", "last2"),
            user_factory("user3", "user3@mail.com", "first3", "last3", role=Role.OPERATOR),
            user_factory("user4", "user4@mail.com", "first4", "last4", role=Role.OPERATOR)
        )
    @pytest.fixture
    def setup_reports(self, report_factory, setup_categories, setup_users):
        user1, user2, user3, user4 = setup_users
        category1, category2, category3 = setup_categories
        return (
            report_factory("title1", "description1", 10.0, 20.0, category1.id, reporter_id=user1.id),
            report_factory("title2", "description2", 20.0, 30.0, category2.id, reporter_id=user2.id),
            report_factory("title3", "description3", 30.0, 40.0, category3.id, reporter_id=user1.id),
            report_factory("title4", "description4", 50.0, 60.0, category1.id, reporter_id=user2.id),
            report_factory("title5", "description5", 70.0, 90.0, category2.id)
        )
    @pytest.fixture
    def setup_messages(self, setup_users, setup_reports, message_factory):
        user1, user2, user3, user4 = setup_users
        report1, report2, report3, report4, _ = setup_reports
        return (
            message_factory(report_id=report1.id, sender_id=user1.id, recipient_id=user3.id, body="messagebody1"),
            message_factory(report_id=report1.id, sender_id=user3.id, recipient_id=user1.id, body="messagebody2"),
            message_factory(report_id=report2.id, sender_id=user2.id, recipient_id=user4.id, body="messagebody3"),
            message_factory(report_id=report3.id, sender_id=user1.id, recipient_id=user2.id, body="messagebody4"),
            message_factory(report_id=report4.id, sender_id=user2.id, recipient_id=user4.id, body="messagebody5")
        )

    @pytest.mark.parametrize(
        ["message", "expected_exception"],
        [
            [Message(report_id=0, sender_id=1, recipient_id=3, body="message_body"), False],
            [Message(report_id=1, sender_id=2, recipient_id=4, body="message_body"), False],
            [Message(report_id=0, sender_id=1, recipient_id=None, body="message_body"), False],
            [Message(report_id=0, sender_id=None, recipient_id=3, body="message_body"), False],
            [Message(report_id=None, sender_id=1, recipient_id=3, body="message_body"), True],
            [Message(report_id=10, sender_id=1, recipient_id=3, body=None), True]
        ]
    )
    def test_add(
        self, session, repository, setup_reports, setup_users,
        message, expected_exception
    ):
        if expected_exception:
            with pytest.raises(IntegrityError):
                repository.add(message)
                session.commit()
        else:
            repository.add(message)
            session.commit()
            added = session.get(Message, message.id)
            assert added is not None
            assert added.id == message.id
            assert added.report_id == message.report_id
            assert added.sender_id == message.sender_id
            assert added.recipient_id == message.recipient_id
            assert added.body == message.body
    
    @pytest.mark.parametrize(
        ["report_idx"],
        [[0], [1], [2], [3], [None]]
    )
    def test_list_for_reports(self, repository, setup_reports, setup_messages, report_idx):
        report = setup_reports[report_idx] if report_idx is not None else None
        messages = [msg for msg in setup_messages if msg.report_id == report.id] if report is not None else []
        retrieved = repository.list_for_report(report.id if report is not None else None)
        assert len(retrieved) == len(messages)
        for msg in retrieved:
            assert msg in messages
