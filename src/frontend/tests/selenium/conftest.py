import os
import pytest
from selenium import webdriver
from pages.login_page import LoginPage
from selenium.webdriver.common.by import By
from selenium.webdriver.support.ui import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC

BASE_URL = os.getenv("FRONTEND_URL", "http://localhost:5173")

CITIZEN_EMAIL = "citizen@example.com"
CITIZEN_PASSWORD = "Citizen123!"

OPERATOR_EMAIL = "operator@example.com"
OPERATOR_PASSWORD = "Operator123!"

ADMIN_EMAIL = "admin@example.com"
ADMIN_PASSWORD = "Admin123!"

IMPLICIT_WAIT = 5
EXPLICIT_WAIT = 10

@pytest.fixture
def base_url():
    return BASE_URL

@pytest.fixture
def driver():
    options = webdriver.ChromeOptions()
    options.add_argument("--window-size=1440,1000")
    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--log-level=3")  # Riduce il rumore nei log
    options.add_experimental_option('excludeSwitches', ['enable-logging'])

    prefs = {
        "credentials_enable_service": False,
        "profile.password_manager_enabled": False,
        "profile.password_manager_leak_detection": False
    }
    options.add_experimental_option("prefs", prefs)

    options.add_argument("--disable-gpu")
    options.add_argument("--no-sandbox")
    options.add_argument("--disable-dev-shm-usage")
    options.add_argument("--log-level=3")
    options.add_experimental_option('excludeSwitches', ['enable-logging'])

    if os.getenv("HEADLESS", "false").lower() == "true":
        options.add_argument("--headless=new")

    driver = webdriver.Chrome(options=options)
    driver.implicitly_wait(IMPLICIT_WAIT)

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
    
@pytest.fixture
def wait(driver):
    return WebDriverWait(driver, EXPLICIT_WAIT)

def find(driver, element_id):
    return driver.find_element(By.ID, element_id)

def wait_for(wait, element_id):
    return wait.until(EC.visibility_of_element_located((By.ID, element_id)))

def wait_clickable(wait, element_id):
    return wait.until(EC.element_to_be_clickable((By.ID, element_id)))

def login(driver, wait, email=CITIZEN_EMAIL, password=CITIZEN_PASSWORD):
    driver.get(BASE_URL)
    wait_for(wait, "login-form")

    find(driver, "login-identifier").clear()
    find(driver, "login-identifier").send_keys(email)

    find(driver, "login-password").clear()
    find(driver, "login-password").send_keys(password)

    find(driver, "login-submit").click()

    wait_for(wait, "app-shell")
    
def logout(driver, wait):
    wait_clickable(wait,  "logout-button").click()
    wait_for(wait, "login-form")
    
def ensure_logged_out(driver, wait):
    driver.get(BASE_URL)
    try:
        logout_button = driver.find_element(By.ID, "logout-button")
        logout_button.click()

        wait_for(wait, "login-form")
    except Exception:
        pass