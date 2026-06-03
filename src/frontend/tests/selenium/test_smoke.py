import time
from pages.base_page import BasePage
from pages.login_page import LoginPage


def test_homepage_loads(driver, base_url):
    page = BasePage(driver, base_url)

    page.open()

    assert "Participium" in driver.title
    time.sleep(3)


def test_login_page_opens(driver, base_url):
    login_page = LoginPage(driver, base_url)

    login_page.open("/login")

    assert "login" in driver.current_url.lower()
    time.sleep(3)