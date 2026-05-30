import time
from .base_page import BasePage


class LoginPage(BasePage):
    def open_login(self):
        self.open("/login")
        self.assert_visible("login-form")

    def login(self, email: str, password: str):
        self.open_login()

        self.type_id("login-identifier", email)
        self.type_id("login-password", password)
        
        time.sleep(3)
        self.click_id("login-submit")

        self.wait.until(lambda d: "/login" not in d.current_url)
        self.visible_by_id("logout-button")

    def assert_login_form_visible(self):
        self.assert_visible("login-form")

    def assert_error_visible(self):
        self.assert_visible("login-error")
