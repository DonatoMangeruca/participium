import pytest
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


PUBLIC_REPORT_ROW_PREFIX = "public-report-row-"
PUBLIC_REPORT_ROW_SELECTOR = f'#public-report-table-body tr[id^="{PUBLIC_REPORT_ROW_PREFIX}"]'


def wait_for_public_report_rows(driver):
	try:
		WebDriverWait(driver, 10).until(
			EC.presence_of_element_located(
				(By.CSS_SELECTOR, PUBLIC_REPORT_ROW_SELECTOR)
			)
		)
	except TimeoutException:
		pytest.skip("No published reports available for report details.")

	rows = driver.find_elements(By.CSS_SELECTOR, PUBLIC_REPORT_ROW_SELECTOR)
	if not rows:
		pytest.skip("No published reports available for report details.")
	return rows


def open_first_report_from_table(driver, page):
	rows = wait_for_public_report_rows(driver)
	row_id = rows[0].get_attribute("id")
	title = driver.find_element(By.ID, f"{row_id}-title").text
	status = driver.find_element(By.ID, f"{row_id}-status").text
	page.click_id(f"{row_id}-open-link")
	WebDriverWait(driver, 10).until(EC.url_contains("/reports/"))
	return row_id, title, status


def test_uc06_select_report_from_public_table(driver, base_url):
	page = BasePage(driver, base_url)
	page.open("/")

	page.assert_visible("public-report-table")
	open_first_report_from_table(driver, page)

	page.assert_visible("report-detail-page")


def test_uc06_report_detail_shows_summary_location_photos_and_updates(driver, base_url):
	page = BasePage(driver, base_url)
	page.open("/")

	page.assert_visible("public-report-table")
	_, title, status = open_first_report_from_table(driver, page)

	page.assert_visible("report-detail-title")
	page.assert_visible("report-detail-description")
	page.assert_visible("report-detail-category-value")
	page.assert_visible("report-detail-map")
	page.assert_visible("report-detail-photos-card")
	page.assert_visible("report-detail-status")
	page.assert_visible("status-history-list")

	assert title in driver.find_element(By.ID, "report-detail-title").text
	assert status in driver.find_element(By.ID, "report-detail-status").text
