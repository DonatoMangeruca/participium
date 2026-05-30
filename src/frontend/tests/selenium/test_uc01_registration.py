import uuid

from pages.registration_page import RegistrationPage
from pages.login_page import LoginPage

def test_uc01_registration_success(driver, base_url):
    email = f"citizen_{uuid.uuid4().hex[:8]}@example.com"
    username = f"user_{uuid.uuid4().hex[:8]}"

    registration_page = RegistrationPage(driver, base_url)

    registration_page.register(
        username=username,
        first_name="Rebecca",
        last_name="Laurenti",
        email=email,
        password="Citizen123!",
    )

    registration_page.assert_visible("register-success")

    registration_page.open_verification_link()

    login_page = LoginPage(driver, base_url)
    login_page.login(email, "Citizen123!")

    login_page.assert_visible("app-shell")
    

def test_uc01_register_duplicate_username(driver, base_url):
    email_1 = f"citizen_{uuid.uuid4().hex[:8]}@example.com"
    email_2 = f"citizen_{uuid.uuid4().hex[:8]}@example.com"
    username = f"user_{uuid.uuid4().hex[:8]}"

    registration_page = RegistrationPage(driver, base_url)

    registration_page.register(username, "Rebecca", "Laurenti", email_1, "Citizen123!")
    registration_page.assert_visible("register-success")

    registration_page.register(username, "Rebecca", "Laurenti", email_2, "Citizen123!")

    registration_page.assert_visible("register-error")
    

def test_uc01_register_duplicate_email(driver, base_url):
    email = f"citizen_{uuid.uuid4().hex[:8]}@example.com"
    username_1 = f"user_{uuid.uuid4().hex[:8]}"
    username_2 = f"user_{uuid.uuid4().hex[:8]}"

    registration_page = RegistrationPage(driver, base_url)

    registration_page.register(username_1, "Rebecca", "Laurenti", email, "Citizen123!")
    registration_page.assert_visible("register-success")

    registration_page.register(username_2, "Rebecca", "Laurenti", email, "Citizen123!")

    registration_page.assert_visible("register-error")
    

def test_uc01_register_missing_required_field(driver, base_url):
    email = f"citizen_{uuid.uuid4().hex[:8]}@example.com"
    username = f"user_{uuid.uuid4().hex[:8]}"

    registration_page = RegistrationPage(driver, base_url)

    registration_page.open_register()

    registration_page.type_id("register-username", username)
    registration_page.type_id("register-first-name", "Rebecca")
    registration_page.type_id("register-last-name", "Laurenti")
    registration_page.type_id("register-email", email)

    registration_page.click_id("register-submit")

    registration_page.assert_visible("register-form")
    

def test_uc01_register_account_inactive(driver, base_url):
    email = f"inactive_{uuid.uuid4().hex[:8]}@example.com"
    username = f"inactive_{uuid.uuid4().hex[:8]}"

    registration_page = RegistrationPage(driver, base_url)

    registration_page.register(username, "Rebecca", "Laurenti", email, "Citizen123!")
    registration_page.assert_visible("register-success")

    login_page = LoginPage(driver, base_url)
    login_page.login(email, "Citizen123!", expect_failure=True)

    login_page.assert_login_form_visible()
    login_page.assert_visible("login-error")