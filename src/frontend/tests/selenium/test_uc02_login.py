import pytest

from conftest import (
    BASE_URL,
    CITIZEN_EMAIL,
    CITIZEN_PASSWORD,
    find,
    wait_for,
    login,
)


class TestLogin:
    def test_login_success(self, driver, wait):

        login(driver, wait)

        app_shell = wait_for(wait, "app-shell")

        assert app_shell.is_displayed()

    def test_login_invalid_credentials(self, driver, wait):

        driver.get(BASE_URL)

        wait_for(wait, "login-form")

        find(driver, "login-identifier").send_keys(CITIZEN_EMAIL)
        find(driver, "login-password").send_keys("WrongPassword123!")

        find(driver, "login-submit").click()

        error = wait_for(wait, "login-error")

        assert error.is_displayed()
        assert error.text.strip() != ""