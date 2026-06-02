import pytest

from pages.login_page import LoginPage
from pages.operator_page import OperatorPage
from pages.dashboard_page import DashboardPage

CITIZEN_MAIL = "citizen@example.com"
CITIZEN_PASSWORD = "Citizen123!"

OPERATOR_MAIL = "operator@example.com"
OPERATOR_PASSWORD = "Operator123!"

@pytest.mark.parametrize(
    ["report_id", "operator_message", "citizen_message", "causes_error"],
    [
        [2, "operator_msg", "citizen_response", False],
        [2, "operator_msg2", "", True]
    ]
)
def test_reply_operator(
    driver, base_url,
    report_id, operator_message, citizen_message, causes_error
):
    login = LoginPage(driver, base_url)
    login.open("/login")
    login.login(OPERATOR_MAIL, OPERATOR_PASSWORD)

    operator_page = OperatorPage(driver, base_url)
    operator_page.inspect_report(report_id)
    
    operator_page.send_message(operator_message)

    login.logout()
    login.login(CITIZEN_MAIL, CITIZEN_PASSWORD)
    dashboard_page = DashboardPage(driver, base_url)
    dashboard_page.open()

    dashboard_page.open_report(report_id)
    dashboard_page.send_message(citizen_message)

    dashboard_page.open()
    dashboard_page.open_report(report_id)

    if causes_error:
        assert citizen_message not in dashboard_page.get_messages()
    else:
        assert citizen_message in dashboard_page.get_messages()