from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait, Select
from selenium.webdriver.support import expected_conditions as EC


class BasePage:
    def __init__(self, driver, base_url, timeout=20):
        self.driver = driver
        self.base_url = base_url
        self.wait = WebDriverWait(driver, timeout)

    def normalize_id(self, value: str) -> str:
        import re
        normalized = value.strip().lower()
        normalized = re.sub(r'[^a-z0-9_-]+', '-', normalized)
        normalized = re.sub(r'^-+|-+$', '', normalized)
        return normalized or 'empty'

    def open(self, path=""):
        self.driver.get(f"{self.base_url}{path}")

    def visible_by_id(self, element_id):
        return self.wait.until(
            EC.visibility_of_element_located((By.ID, element_id))
        )

    def clickable_by_id(self, element_id):
        return self.wait.until(
            EC.element_to_be_clickable((By.ID, element_id))
        )

    def click_id(self, element_id):
        self.clickable_by_id(element_id).click()

    def type_id(self, element_id, value):
        element = self.visible_by_id(element_id)
        element.click()
        from selenium.webdriver.common.keys import Keys
        element.send_keys(Keys.CONTROL + "a")
        element.send_keys(Keys.BACKSPACE)
        element.send_keys(value)

    def select_by_value(self, element_id, value):
        element = self.visible_by_id(element_id)
        Select(element).select_by_value(value)

    def wait_for_url(self, path):
        return self.wait.until(
            EC.url_to_be(f"{self.base_url}{path}")
        )

    def wait_for_url_contains(self, text):
        return self.wait.until(
            EC.url_contains(text)
        )

    def wait_for_title(self, title):
        return self.wait.until(
            EC.title_is(title)
        )

    def visible_by_id_prefix(self, prefix):
        return self.wait.until(
            EC.visibility_of_element_located(
                (By.CSS_SELECTOR, f'[id^="{prefix}"]')
            )
        )
    
    def select_id(self, element_id, option):
        element = Select(self.visible_by_id(element_id))
        element.select_by_value(option)

    def click_id_prefix(self, prefix):
        self.visible_by_id_prefix(prefix).click()

    def scroll_to_id(self, element_id):
        element = self.visible_by_id(element_id)
        self.driver.execute_script("arguments[0].scrollIntoView();", element)

    def assert_visible(self, element_id):
        assert self.visible_by_id(element_id).is_displayed()