from .base_page import BasePage

class LoginPage(BasePage):
    def login(self, email: str, password: str):
        self.open("/login")

        self.type_id("login-identifier", email)
        self.type_id("login-password", password)

        self.click_id("login-submit")

        self.visible_by_id("dashboard-page")