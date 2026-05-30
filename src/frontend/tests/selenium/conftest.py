import os
import pytest
from selenium import webdriver


@pytest.fixture
def base_url():
    return os.getenv("FRONTEND_URL", "http://localhost:5173")


@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()

    options.add_argument("--window-size=1440,1000")
    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    }
    options.add_experimental_option("prefs", prefs)

    if os.getenv("HEADLESS", "false").lower() == "true":
        options.add_argument("--headless=new")

    driver = webdriver.Chrome(options=options)

    yield driver

    driver.quit()