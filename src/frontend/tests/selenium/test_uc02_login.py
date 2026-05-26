import pytest
import uuid

from conftest import (
    BASE_URL,
    CITIZEN_EMAIL,
    CITIZEN_PASSWORD,
    OPERATOR_EMAIL,
    OPERATOR_PASSWORD,
    ADMIN_EMAIL,
    ADMIN_PASSWORD,
    find,
    wait_for,
    login,
    logout,
    ensure_logged_out,
)


class TestLogin:
    @pytest.fixture(autouse=True)
    def setup(self, driver, wait):
        ensure_logged_out(driver, wait)

    def test_login_citizen(self, driver, wait):
        login(driver, wait, CITIZEN_EMAIL, CITIZEN_PASSWORD)

        app_shell = wait_for(wait, "app-shell")

        assert app_shell.is_displayed()
        assert "/operator" not in driver.current_url
        assert "/admin" not in driver.current_url

        logout(driver, wait)
        
    def test_login_operator(self, driver, wait):
        login(driver, wait, OPERATOR_EMAIL, OPERATOR_PASSWORD)

        operator_page = wait_for(wait, "operator-page")

        assert operator_page.is_displayed()
        assert "operator" in driver.current_url

        logout(driver, wait)
        
    def test_login_admin(self, driver, wait):
        login(driver, wait, ADMIN_EMAIL, ADMIN_PASSWORD)

        admin_page = wait_for(wait, "admin-page")

        assert admin_page.is_displayed()
        assert "admin" in driver.current_url

        logout(driver, wait)
        
    def test_login_invalid_credentials(self, driver, wait):
        driver.get(BASE_URL)

        wait_for(wait, "login-form")

        find(driver, "login-identifier").send_keys(CITIZEN_EMAIL)
        find(driver, "login-password").send_keys("WrongPassword123!")

        find(driver, "login-submit").click()

        error = wait_for(wait, "login-error")

        assert error.is_displayed()
        
    def test_login_unverified_account(self, driver, wait):
        unique = uuid.uuid4().hex[:8]
        username = f"unverified_{unique}"
        email = f"unverified_{unique}@example.com"
        password = "Citizen123!"
        driver.get(f"{BASE_URL}/register")

        wait_for(wait, "register-form")

        find(driver, "register-username").send_keys(username)
        find(driver, "register-first-name").send_keys("Test")
        find(driver, "register-last-name").send_keys("Citizen")
        find(driver, "register-email").send_keys(email)
        find(driver, "register-password").send_keys(password)

        find(driver, "register-submit").click()

        wait_for(wait, "register-success")

        driver.get(f"{BASE_URL}/login")

        wait_for(wait, "login-form")

        identifier_input = find(driver, "login-identifier")
        identifier_input.clear()
        identifier_input.send_keys(email)

        password_input = find(driver, "login-password")
        password_input.clear()
        password_input.send_keys(password)
        find(driver, "login-submit").click()

        error = wait_for(wait, "login-error")

        assert error.is_displayed()
        assert error.text == "Email verification is required before login."