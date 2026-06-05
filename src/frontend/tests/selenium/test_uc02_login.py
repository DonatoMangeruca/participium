import pytest
import uuid
from pages.login_page import LoginPage
from pages.registration_page import RegistrationPage
from conftest import ensure_logged_out

@pytest.fixture(autouse=True)
def setup_logged_out(driver, wait):
    ensure_logged_out(driver, wait)

@pytest.mark.parametrize(
    "email,password,expected_element",
    [
        ("citizen@example.com", "Citizen123!", "app-shell"),
        ("operator@example.com", "Operator123!", "app-shell"),
        ("admin@example.com", "Admin123!", "app-shell"),
    ],
)
def test_uc02_login_success(driver, base_url, email, password, expected_element):

    login_page = LoginPage(driver, base_url)

    login_page.login(email, password)

    login_page.assert_visible(expected_element)
    
    
def test_uc02_login_invalid_credentials(driver, base_url):

    login_page = LoginPage(driver, base_url)

    login_page.login("citizen@example.com", "WrongPassword123!", expect_failure=True)

    login_page.assert_login_form_visible()
    login_page.assert_error_visible()
    

def test_uc02_login_unverified_account(driver, base_url):
    email = f"unverified_{uuid.uuid4().hex[:8]}@example.com"
    username = f"unverified_{uuid.uuid4().hex[:8]}"

    registration_page = RegistrationPage(driver, base_url)
    registration_page.register(
        username=username,
        first_name="Rebecca",
        last_name="Laurenti",
        email=email,
        password="Citizen123!",
    )

    registration_page.assert_visible("register-success")

    login_page = LoginPage(driver, base_url)
    login_page.login(email, "Citizen123!", expect_failure=True)

    login_page.assert_login_form_visible()
    login_page.assert_visible("login-error")