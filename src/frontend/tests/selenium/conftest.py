import os
import pytest
from selenium import webdriver
from pages.login_page import LoginPage


@pytest.fixture
def base_url():
    return os.getenv("FRONTEND_URL", "http://localhost:5173")


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()

    options.add_argument("--window-size=1440,1000")

    if os.getenv("HEADLESS", "false").lower() == "true":
        options.add_argument("--headless=new")

    driver = webdriver.Chrome(options=options)

    yield driver

    driver.quit()


@pytest.fixture
def citizen_session(driver, base_url):
    login_page = LoginPage(driver, base_url)
    login_page.login("citizen@example.com", "Citizen123!")
    return driver


@pytest.fixture
def operator_session(driver, base_url):
    login_page = LoginPage(driver, base_url)
    login_page.login("operator@example.com", "Operator123!")
    return driver


@pytest.fixture
def admin_session(driver, base_url):
    login_page = LoginPage(driver, base_url)
    login_page.login("admin@example.com", "Admin123!")
    return driver