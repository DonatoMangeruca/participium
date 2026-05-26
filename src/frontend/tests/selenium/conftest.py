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

    if os.getenv("HEADLESS", "false").lower() == "true":
        options.add_argument("--headless=new")

    driver = webdriver.Chrome(options=options)

    yield driver

    driver.quit()