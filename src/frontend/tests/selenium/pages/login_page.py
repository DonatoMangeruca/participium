import time
from .base_page import BasePage

class LoginPage(BasePage):
    def login(self, email: str, password: str):
        self.open("/login")

        self.type_id("login-identifier", email)
        self.type_id("login-password", password)
        
        time.sleep(3)
        self.click_id("login-submit")

        self.wait.until(lambda d: "/login" not in d.current_url)
        self.visible_by_id("logout-button")
