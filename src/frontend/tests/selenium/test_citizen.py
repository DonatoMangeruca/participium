import time
from pathlib import Path

from selenium.webdriver.common.by import By

from pages.base_page import BasePage
from pages.login_page import LoginPage


CITIZEN_EMAIL = "citizen@example.com"
CITIZEN_PASSWORD = "Citizen123!"


def test_uc03_citizen_can_submit_report(driver, base_url):
    """UC-03 Submit report."""

    title = f"Selenium acceptance report {int(time.time())}"

    LoginPage(driver, base_url).login(
        CITIZEN_EMAIL,
        CITIZEN_PASSWORD,
    )

    page = BasePage(driver, base_url)
    page.open("/reports/new")

    page.type_id("report-title", title)
    page.type_id("report-description", "Created by Selenium test suite.")
    page.type_id("report-latitude", "45.0703")
    page.type_id("report-longitude", "7.6869")

    page.click_id_prefix("category-option-")

    photo_path = Path(__file__).parent / "fixtures" / "report_photo.png"
    page.type_id("report-photos", str(photo_path))

    page.click_id("new-report-submit")

    page.assert_visible("report-detail-page")

    assert "/reports/" in driver.current_url
    assert driver.find_element(By.ID, "report-detail-title").text == title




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

    page.click_id("follow-button")

    page.assert_visible("report-detail-followers")

    assert "Unfollow report" in driver.page_source
