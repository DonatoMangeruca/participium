import pytest
from pages.login_page import LoginPage
from pages.operator_page import OperatorPage
from selenium.webdriver.support.select import Select

OPERATOR_MAIL = "operator@example.com"
OPERATOR_PASSWORD = "Operator123!"

@pytest.mark.parametrize(
    ["report_id"],
    [[1]]
)
def test_manage_report_assign(
    driver, base_url,
    report_id
):
    login = LoginPage(driver, base_url)
    login.open("/login")
    login.login(OPERATOR_MAIL, OPERATOR_PASSWORD)

    operator_page = OperatorPage(driver, base_url)
    operator_page.assign_report(report_id)
    operator_page.assert_assigned(report_id)

@pytest.mark.parametrize(
    ["report_id", "new_status", "note", "causes_error"],
    [
        [1, "In Progress", "note_example", False],
        [1, "Assigned", "note_example", True],
        [1, "Rejected", "", True],
        [1, "Rejected", "note_example", False]
    ]
)
def test_change_status(
    driver, base_url,
    report_id, new_status, note, causes_error
):
    login = LoginPage(driver, base_url)
    login.open("/login")
    login.login(OPERATOR_MAIL, OPERATOR_PASSWORD)

    operator_page = OperatorPage(driver, base_url)
    operator_page.modify_report_status(report_id, new_status, note)

    if causes_error:
        operator_page.assert_visible("operator-error")
    else:
        element = operator_page.visible_by_id(f"assigned-report-status-{report_id}")
        assert new_status == Select(element).first_selected_option.get_attribute("value")

@pytest.mark.parametrize(
    ["report_id"],
    [[1], [2]]
)
def test_inspect_report(
    driver, base_url,
    report_id
):
    login = LoginPage(driver, base_url)
    login.open("/login")
    login.login(OPERATOR_MAIL, OPERATOR_PASSWORD)

    operator_page = OperatorPage(driver, base_url)
    operator_page.inspect_report(report_id)