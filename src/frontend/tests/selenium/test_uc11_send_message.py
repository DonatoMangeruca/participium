import pytest
from pages.login_page import LoginPage
from pages.operator_page import OperatorPage
from pages.dashboard_page import DashboardPage

CITIZEN_MAIL = "citizen@example.com"
CITIZEN_PASSWORD = "Citizen123!"

OPERATOR_MAIL = "operator@example.com"
OPERATOR_PASSWORD = "Operator123!"

@pytest.mark.parametrize(
    ["report_id", "message_body", "causes_error"],
    [
        [2, "msg_body", False],
        [2, "", True]
    ]
)
def test_send_message(
    driver, base_url,
    report_id, message_body, causes_error
):
    login = LoginPage(driver, base_url)
    login.open("/login")
    login.login(OPERATOR_MAIL, OPERATOR_PASSWORD)

    operator_page = OperatorPage(driver, base_url)
    operator_page.inspect_report(report_id)
    
    operator_page.send_message(message_body)
    operator_page.open()
    operator_page.inspect_report(report_id)

    if causes_error:
        assert message_body not in operator_page.get_messages()
    else:
        assert message_body in operator_page.get_messages()

        login.logout()
        login.login(CITIZEN_MAIL, CITIZEN_PASSWORD)

        dashboard_page = DashboardPage(driver, base_url)
        dashboard_page.open()

        notifications = [notification["body"] for notification in dashboard_page.get_notifications()]
        assert f"Lucia Operator: {message_body}" in notifications

