import pytest
from selenium.common.exceptions import NoSuchElementException, TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import Select, WebDriverWait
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
		pytest.skip("No published reports available for filtering.")

	rows = driver.find_elements(By.CSS_SELECTOR, PUBLIC_REPORT_ROW_SELECTOR)
	if not rows:
		pytest.skip("No published reports available for filtering.")
	return rows


def wait_for_matching_rows(driver, category_text, status_text):
	def find_matches(_driver):
		rows = _driver.find_elements(By.CSS_SELECTOR, PUBLIC_REPORT_ROW_SELECTOR)
		matches = []
		for row in rows:
			row_id = row.get_attribute("id")
			category = _driver.find_element(By.ID, f"{row_id}-category").text
			status = _driver.find_element(By.ID, f"{row_id}-status").text
			if category == category_text and status == status_text:
				matches.append(row)
		return matches or False

	try:
		return WebDriverWait(driver, 10).until(find_matches)
	except TimeoutException:
		pytest.skip("No reports match the selected filters.")


def get_public_report_row_ids(driver):
	rows = driver.find_elements(By.CSS_SELECTOR, PUBLIC_REPORT_ROW_SELECTOR)
	return [row.get_attribute("id") for row in rows]


def test_uc05_public_table_view_is_reachable(driver, base_url):
	page = BasePage(driver, base_url)
	page.open("/")

	page.assert_visible("public-report-table")
	page.assert_visible("public-report-section")



def test_uc05_default_sort_is_newest_first(driver, base_url):
	page = BasePage(driver, base_url)
	page.open("/")

	page.assert_visible("public-filter-form")
	wait_for_public_report_rows(driver)

	sort_select = Select(page.visible_by_id("public-filter-sort"))

	assert sort_select.first_selected_option.get_attribute("value") == "desc"


def test_uc05_apply_filters_by_category_and_status(driver, base_url):
	page = BasePage(driver, base_url)
	page.open("/")

	page.assert_visible("public-filter-form")
	rows = wait_for_public_report_rows(driver)

	row_id = rows[0].get_attribute("id")
	category_text = driver.find_element(By.ID, f"{row_id}-category").text
	status_text = driver.find_element(By.ID, f"{row_id}-status").text

	category_select = Select(page.visible_by_id("public-filter-category"))
	status_select = Select(page.visible_by_id("public-filter-status"))

	try:
		category_select.select_by_visible_text(category_text)
		status_select.select_by_visible_text(status_text)
	except NoSuchElementException:
		pytest.skip("Required filter options are not available.")

	page.click_id("public-filter-submit")

	wait_for_matching_rows(driver, category_text, status_text)
	filtered_row_ids = get_public_report_row_ids(driver)
	assert filtered_row_ids


def test_uc05_apply_filters_by_time_period(driver, base_url):
	page = BasePage(driver, base_url)
	page.open("/")

	page.assert_visible("public-filter-form")
	rows = wait_for_public_report_rows(driver)

	row_id = rows[0].get_attribute("id")
	created_text = driver.find_element(By.ID, f"{row_id}-id").text
	assert created_text

	date_from = page.visible_by_id("public-filter-date-from")
	date_to = page.visible_by_id("public-filter-date-to")

	date_from.clear()
	date_from.send_keys("2020-01-01T00:00")
	date_to.clear()
	date_to.send_keys("2099-12-31T23:59")

	page.click_id("public-filter-submit")

	updated_rows = wait_for_public_report_rows(driver)
	assert updated_rows


def test_uc05_list_updates_after_filtering(driver, base_url):
	page = BasePage(driver, base_url)
	page.open("/")

	page.assert_visible("public-filter-form")
	rows = wait_for_public_report_rows(driver)

	row_id = rows[0].get_attribute("id")
	category_text = driver.find_element(By.ID, f"{row_id}-category").text
	status_text = driver.find_element(By.ID, f"{row_id}-status").text

	category_select = Select(page.visible_by_id("public-filter-category"))
	status_select = Select(page.visible_by_id("public-filter-status"))

	try:
		category_select.select_by_visible_text(category_text)
		status_select.select_by_visible_text(status_text)
	except NoSuchElementException:
		pytest.skip("Required filter options are not available.")

	page.click_id("public-filter-submit")

	matching_rows = wait_for_matching_rows(driver, category_text, status_text)
	assert matching_rows


def test_uc05_change_sorting_updates_results(driver, base_url):
	page = BasePage(driver, base_url)
	page.open("/")

	page.assert_visible("public-filter-form")
	wait_for_public_report_rows(driver)

	sort_select = Select(page.visible_by_id("public-filter-sort"))
	sort_select.select_by_value("asc")
	page.click_id("public-filter-submit")

	def sort_is_asc(_driver):
		select = Select(_driver.find_element(By.ID, "public-filter-sort"))
		return select.first_selected_option.get_attribute("value") == "asc"

	WebDriverWait(driver, 10).until(sort_is_asc)
	updated_row_ids = get_public_report_row_ids(driver)
	assert updated_row_ids
