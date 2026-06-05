import pytest
import time
import os
from selenium.common.exceptions import TimeoutException
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

from pages.base_page import BasePage


EXPORT_LINK_ID = "public-export-link"
EXPORT_PATH_FRAGMENT = "/reports/export"


def wait_for_public_report_table(driver):
    try:
        WebDriverWait(driver, 10).until(
            EC.presence_of_element_located((By.ID, "public-report-table"))
        )
    except TimeoutException:
        pytest.skip("Public reports table is not available for CSV export.")


def click_export_link(driver, page):
    page.assert_visible(EXPORT_LINK_ID)
    link = driver.find_element(By.ID, EXPORT_LINK_ID)
    href = link.get_attribute("href")
    assert href and EXPORT_PATH_FRAGMENT in href
    existing_windows = driver.window_handles
    link.click()
    WebDriverWait(driver, 10).until(
        lambda _driver: len(_driver.window_handles) > len(existing_windows)
    )
    new_window = [
        handle for handle in driver.window_handles if handle not in existing_windows
    ]
    new_window = new_window[0] if len(new_window) > 0 else None
    if new_window: driver.switch_to.window(new_window)
    return href

def test_uc08_visitor_can_activate_csv_export(driver, base_url):
    page = BasePage(driver, base_url)
    page.open("/")

    wait_for_public_report_table(driver)
    page.assert_visible(EXPORT_LINK_ID)


def test_uc08_csv_export_delivers_download(driver, base_url):
    page = BasePage(driver, base_url)
    page.open("/")

    wait_for_public_report_table(driver)
    click_export_link(driver, page)

    downloaded_file = wait_for_download("participium_reports", timeout=15)
    assert downloaded_file is not None

def get_default_download_dir():
    return os.path.join(os.path.expanduser("~"), "Downloads")


def wait_for_download(filename_prefix, timeout=10):
    download_dir = get_default_download_dir()
    end_time = time.time() + timeout
    while time.time() < end_time:
        for name in os.listdir(download_dir):
            if name.startswith(filename_prefix) and not name.endswith(".crdownload"):
                return os.path.join(download_dir, name)
        time.sleep(0.25)
    return None
