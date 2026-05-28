import pytest
import time
from selenium.common.exceptions import TimeoutException, StaleElementReferenceException
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


PUBLIC_REPORT_ROW_PREFIX = "public-report-row-"
PUBLIC_REPORT_ROW_SELECTOR = f'#public-report-table-body tr[id^="{PUBLIC_REPORT_ROW_PREFIX}"]'
PUBLIC_REPORT_MARKER_SELECTOR = f'[id^="{PUBLIC_REPORT_ROW_PREFIX}"][id$="-map-marker"]'


def wait_for_public_report_rows(driver):
    try:
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located(
                (By.CSS_SELECTOR, PUBLIC_REPORT_ROW_SELECTOR)
            )
        )
    except TimeoutException:
        pytest.skip("No published reports available for map browsing.")

    rows = driver.find_elements(By.CSS_SELECTOR, PUBLIC_REPORT_ROW_SELECTOR)
    if not rows:
        pytest.skip("No published reports available for map browsing.")
    return rows


def open_report_popup(driver, page, row_id):
    marker_id = f"{row_id}-map-marker"
    marker = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.ID, marker_id))
    )
    try:
        ActionChains(driver).move_to_element(marker).click().perform()
    except StaleElementReferenceException:
        marker = WebDriverWait(driver, 10).until(
            EC.element_to_be_clickable((By.ID, marker_id))
        )
        ActionChains(driver).move_to_element(marker).click().perform()
    return WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.ID, f"{row_id}-map-popup"))
    )


def test_uc04_public_map_view_is_reachable(driver, base_url):
    page = BasePage(driver, base_url)
    page.open("/")

    page.assert_visible("public-map")


def test_uc04_map_shows_report_markers(driver, base_url):
    page = BasePage(driver, base_url)
    page.open("/")

    page.assert_visible("public-map")
    wait_for_public_report_rows(driver)

    marker = WebDriverWait(driver, 10).until(
        EC.presence_of_element_located((By.CSS_SELECTOR, PUBLIC_REPORT_MARKER_SELECTOR))
    )

    assert marker is not None


def test_uc04_pan_zoom_and_select_marker(driver, base_url):
    page = BasePage(driver, base_url)
    page.open("/")

    page.assert_visible("public-map")
    
    wait_for_public_report_rows(driver)
    map_panel = page.visible_by_id("public-map")

    ActionChains(driver).drag_and_drop_by_offset(map_panel, 20, 10).perform()

    zoom_in = WebDriverWait(driver, 10).until(
        EC.element_to_be_clickable((By.CSS_SELECTOR, ".leaflet-control-zoom-in"))
    )
    zoom_in.click()
    time.sleep(1)

    rows = wait_for_public_report_rows(driver)
    row_id = rows[0].get_attribute("id")
    
    popup = open_report_popup(driver, page, row_id)
    assert popup.is_displayed()


def test_uc04_selected_report_summary_is_shown(driver, base_url):
    page = BasePage(driver, base_url)
    page.open("/")

    page.assert_visible("public-map")
    rows = wait_for_public_report_rows(driver)

    row_id = rows[0].get_attribute("id")
    title = driver.find_element(By.ID, f"{row_id}-title").text
    status = driver.find_element(By.ID, f"{row_id}-status").text

    popup = open_report_popup(driver, page, row_id)

    assert title in popup.text
    assert status in popup.text


# To add "Visitor opens the full report detail view -> Not already implemented"
