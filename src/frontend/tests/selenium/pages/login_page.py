import time
from .base_page import BasePage

class LoginPage(BasePage):
    def login(self, email: str, password: str):
        self.open("/login")

        self.type_id("login-identifier", email)
        self.type_id("login-password", password)

        # Piccolo ritardo per assicurarsi che React abbia registrato l'input
        time.sleep(1)

        self.click_id("login-submit")

        # Wait for redirect to dashboard to ensure login is complete
        self.wait_for_url_contains("/dashboard")