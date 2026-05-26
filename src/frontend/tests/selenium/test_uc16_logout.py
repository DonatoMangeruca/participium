import pytest

from conftest import (
    BASE_URL,
    login,
    logout,
    wait_for,
)

class TestLogout:
    """UC-16: Registered citizen logout."""

    def test_logout_success(self, driver, wait):
        login(driver, wait)

        wait_for(wait, "app-shell")

        logout(driver, wait)

        login_form = wait_for(wait, "login-form")

        assert login_form.is_displayed()

    def test_redirect_login_after_logout(self, driver, wait):
        login(driver, wait)

        wait_for(wait, "app-shell")

        logout(driver, wait)

        driver.get(f"{BASE_URL}/profile")
        print("CURRENT URL:", driver.current_url)
        print("PAGE SOURCE:", driver.page_source[:500])

        login_form = wait_for(wait, "login-form")

        assert login_form.is_displayed()