import pytest
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait

from pages.base_page import BasePage
from pages.login_page import LoginPage


CITIZEN_EMAIL = "citizen@example.com"
CITIZEN_PASSWORD = "Citizen123!"

@pytest.mark.implementation_bug(
    reason="BUG-#01: the GUI does not update after the first follow click, even if the backend gives 200"
)
def test_uc07_citizen_can_follow_report(driver, base_url):
    """UC-07 Follow report."""

    LoginPage(driver, base_url).login(
        CITIZEN_EMAIL,
        CITIZEN_PASSWORD,
    )

    page = BasePage(driver, base_url)
    page.open("/reports/2")

    page.assert_visible("report-detail-title")
    page.assert_visible("follow-button")

    before = int(
        page.visible_by_id("report-detail-followers-value").text
    )

    page.click_id("follow-button")
    WebDriverWait(driver, 5).until(
        lambda d: d.find_element(By.ID, "follow-button").text == "Unfollow report"
    )

    after = int(
        page.visible_by_id("report-detail-followers-value").text
    )

    assert "Unfollow report" in driver.page_source
    assert after == before + 1


@pytest.mark.implementation_bug(
    reason="BUG-#01: the GUI does not update after the first follow click, even if the backend gives 200"
)
def test_uc07_citizen_can_unfollow_report(driver, base_url):
    """UC-07 Extension 3a: citizen can unfollow an already followed report."""
    # da eseguire dopo il test sul main success scenario

    LoginPage(driver, base_url).login(
        CITIZEN_EMAIL,
        CITIZEN_PASSWORD,
    )

    page = BasePage(driver, base_url)
    page.open("/reports/2")

    page.assert_visible("report-detail-title")
    page.assert_visible("follow-button")

    follow_button = page.visible_by_id("follow-button")

    # Arrange: make sure the report is already followed
    if follow_button.text.strip() == "Follow report":
        page.click_id("follow-button")
        WebDriverWait(driver, 5).until(
            lambda d: d.find_element(By.ID, "follow-button").text.strip() == "Unfollow report"
        )

    before = int(
        page.visible_by_id("report-detail-followers-value").text
    )

    page.click_id("follow-button")

    WebDriverWait(driver, 5).until(
        lambda d: d.find_element(By.ID, "follow-button").text.strip() == "Follow report"
    )

    after = int(
        page.visible_by_id("report-detail-followers-value").text
    )

    assert after == before - 1

def test_uc07_guest_cannot_follow_report(driver, base_url):
    """UC-07 Extension 3b: guest users cannot follow reports."""

    page = BasePage(driver, base_url)
    page.open("/reports/2")

    page.assert_visible("report-detail-title")

    assert "follow-button" not in driver.page_source