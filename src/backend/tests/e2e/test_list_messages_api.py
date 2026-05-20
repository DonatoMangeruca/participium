import pytest

from participium.core.security import hash_password
from participium.database import remove_session
from participium.models import Category, Message, Report, User
from participium.models.enums import ReportStatus, Role
from tests.e2e.fixtures import application, client, session

# non uso fixtures.TestData perchè gli oggetti sono dipendenti tra loro
def create_test_data(session):
    citizen = User(
        username="message_user",
        first_name="Message",
        last_name="User",
        email="message@example.com",
        password_hash=hash_password("password123"),
        role=Role.CITIZEN,
        is_active=True,
        is_email_verified=True,
        email_notifications_enabled=True,
    )

    other_user = User(
        username="other_message_user",
        first_name="Other",
        last_name="User",
        email="other.message@example.com",
        password_hash=hash_password("password123"),
        role=Role.CITIZEN,
        is_active=True,
        is_email_verified=True,
        email_notifications_enabled=True,
    )

    category = Category(
        name="Roads",
        is_active=True,
    )

    session.add_all([citizen, other_user, category])
    session.flush()

    report = Report(
        title="Broken streetlight",
        description="The streetlight is broken.",
        latitude=45.0,
        longitude=7.0,
        status=ReportStatus.PENDING_APPROVAL,
        is_anonymous=False,
        reporter_id=citizen.id,
        category_id=category.id,
    )

    session.add(report)
    session.flush()

    message = Message(
        report_id=report.id,
        sender_id=citizen.id,
        recipient_id=None,
        body="Hello, this is a test message.",
    )

    session.add(message)
    session.commit()

    return citizen, other_user, report, message


@pytest.mark.e2e
def test_list_messages_requires_authentication(session, client):
    _, _, report, _ = create_test_data(session)

    res = client.get(f"/api/v1/reports/{report.id}/messages")

    assert res.status_code == 401
    assert res.get_json()["error"] == "Authentication required."


@pytest.mark.e2e
def test_list_messages_returns_report_messages(session, client):
    citizen, _, report, _ = create_test_data(session)
    remove_session()

    with client.session_transaction() as flask_session:
        flask_session["user_id"] = citizen.id

    res = client.get(f"/api/v1/reports/{report.id}/messages")

    assert res.status_code == 200

    payload = res.get_json()

    assert isinstance(payload, list)
    assert len(payload) == 1
    assert payload[0]["body"] == "Hello, this is a test message."
    assert payload[0]["report_id"] == report.id
    assert payload[0]["sender"]["id"] == citizen.id


@pytest.mark.e2e
def test_list_messages_returns_403_for_user_without_access(session, client):
    _, other_user, report, _ = create_test_data(session)
    remove_session()

    with client.session_transaction() as flask_session:
        flask_session["user_id"] = other_user.id

    res = client.get(f"/api/v1/reports/{report.id}/messages")

    assert res.status_code == 403
    assert res.get_json()["error"] == "You do not have access to this report."