import pytest
from tests.integration.fixtures import session, TestData
from participium.repositories.message_repository import MessageRepository
from participium.models.enums import Role
from participium.models.message import Message
from participium.models.category import Category
from participium.models.user import User
from participium.models.report import Report
from sqlalchemy.exc import IntegrityError

@pytest.mark.integration
class TestMessageRepository:
    @pytest.fixture
    def repository(self, session):
        return MessageRepository(session)

    TEST_ADD_INPUT = TestData({
        "category1": (Category, {
            "name": "category_name1",
        }),
        "category2": (Category, {
            "name": "category_name2"
        }),
        "user1": (User, {
            "username": "username1",
            "email": "user1@mail.com",
            "first_name": "first1",
            "last_name": "last1",
            "password_hash": "pass_hash1",
            "role": Role.CITIZEN
        }),
        "user2": (User, {
            "username": "username2",
            "email": "user2@mail.com",
            "first_name": "first2",
            "last_name": "last2",
            "password_hash": "pass_hash2",
            "role": Role.CITIZEN
        }),
        "user3": (User, {
            "username": "username3",
            "email": "user3@mail.com",
            "first_name": "first3",
            "last_name": "last3",
            "password_hash": "pass_hash3",
            "role": Role.OPERATOR
        }),
        "report1": (Report, {
            "title": "title1",
            "description": "description1",
            "latitude": 10.0,
            "longitude": 20.0,
            "reporter": "user1",
            "category": "category1"
        }),
        "report2": (Report, {
            "title": "title2",
            "description": "description2",
            "latitude": 20,
            "longitude": 40.0,
            "reporter": "user1",
            "category": "category2"
        }),
    })

    @pytest.mark.parametrize(
        ["input_data", "report", "sender", "recipient", "body", "expected_exception"],
        [
            [TEST_ADD_INPUT, "report1", "user1", "user2", "msg_body", False],
            [TEST_ADD_INPUT, None, "user1", "user2", "msg_body", True],
            [TEST_ADD_INPUT, "report1", "user1", "user2", None, True],
        ]
    )
    def test_add(self, session, repository, input_data, report, sender, recipient, body, expected_exception):
        input_data.setup_and_commit(session)
        if expected_exception:
            with pytest.raises(IntegrityError):
                report = input_data.get_by_id(report)
                repository.add(Message(
                    report_id = report.id if report is not None else None,
                    sender_id = input_data.get_by_id(sender).id,
                    recipient_id = input_data.get_by_id(recipient).id,
                    body = body
                ))
                session.commit()
        else:
            message = Message(
                report_id = input_data.get_by_id(report).id,
                sender_id = input_data.get_by_id(sender).id,
                recipient_id = input_data.get_by_id(recipient).id,
                body = body
            )
            repository.add(message)
            session.commit()
            added = session.get(Message, message.id)
            assert added is not None
            assert added.id == message.id
            assert added.report_id == message.report_id
            assert added.sender_id == message.sender_id
            assert added.recipient_id == message.recipient_id
            assert added.body == message.body
    
    TEST_LIST_FOR_REPORTS_INPUT = TestData({
        "category1": (Category, {
            "name": "category_name1",
        }),
        "category2": (Category, {
            "name": "category_name2"
        }),
        "user1": (User, {
            "username": "username1",
            "email": "user1@mail.com",
            "first_name": "first1",
            "last_name": "last1",
            "password_hash": "pass_hash1",
            "role": Role.CITIZEN
        }),
        "user2": (User, {
            "username": "username2",
            "email": "user2@mail.com",
            "first_name": "first2",
            "last_name": "last2",
            "password_hash": "pass_hash2",
            "role": Role.CITIZEN
        }),
        "user3": (User, {
            "username": "username3",
            "email": "user3@mail.com",
            "first_name": "first3",
            "last_name": "last3",
            "password_hash": "pass_hash3",
            "role": Role.OPERATOR
        }),
        "report1": (Report, {
            "title": "title1",
            "description": "description1",
            "latitude": 10.0,
            "longitude": 20.0,
            "reporter": "user1",
            "category": "category1"
        }),
        "report2": (Report, {
            "title": "title2",
            "description": "description2",
            "latitude": 20.0,
            "longitude": 40.0,
            "reporter": "user1",
            "category": "category2"
        }),
        "report3": (Report, {
            "title": "title3",
            "description": "description3",
            "latitude": 60.0,
            "longitude": 100.0,
            "reporter": "user3",
            "category": "category2"
        }),
        "message1": (Message, {
            "report": "report1",
            "sender": "user1",
            "recipient": "user2",
            "body": "msg_body1"
        }),
        "message2": (Message, {
            "report": "report1",
            "sender": "user2",
            "recipient": "user1",
            "body": "msg_body2"
        }),
        "message3": (Message, {
            "report": "report2",
            "sender": "user1",
            "recipient": "user3",
            "body": "msg_body3"
        })
    })

    @pytest.mark.parametrize(
        ["input_data", "report", "expected_messages"],
        [
            [TEST_LIST_FOR_REPORTS_INPUT, "report1", ["message1", "message2"]],
            [TEST_LIST_FOR_REPORTS_INPUT, "report2", ["message3"]],
            [TEST_LIST_FOR_REPORTS_INPUT, "report1", ["message1", "message2"]],
            [TEST_LIST_FOR_REPORTS_INPUT, "report3", []],
        ]
    )
    def test_list_for_reports(self, session, repository, input_data, report, expected_messages):
        input_data.setup_and_commit(session)
        messages = [input_data.get_by_id(msg) for msg in expected_messages]
        res = repository.list_for_report(input_data.get_by_id(report).id)
        assert len(res) == len(messages)
        for msg in res:
            assert msg in messages