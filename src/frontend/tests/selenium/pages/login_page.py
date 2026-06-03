import time
from .base_page import BasePage


class LoginPage(BasePage):
    def open_login(self):
        self.open("/login")
        self.assert_visible("login-form")

    def login(self, email: str, password: str, expect_failure=False):
        self.open_login()

        self.type_id("login-identifier", email)
        self.type_id("login-password", password)
        self.click_id("login-submit")

        if not expect_failure:
            self.assert_logged_in()

    def logout(self):
        self.click_id("logout-button")

    def assert_logged_in(self):
        self.assert_visible("logout-button")

    def assert_login_form_visible(self):
        self.assert_visible("login-form")

    def assert_error_visible(self):
        self.assert_visible("login-error")