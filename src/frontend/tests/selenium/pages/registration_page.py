from .base_page import BasePage


class RegistrationPage(BasePage):

    def open_register(self):
        self.open("/register")
        self.assert_visible("register-form")

    def register(self, username, first_name, last_name, email, password):
        self.open_register()

        self.type_id("register-username", username)
        self.type_id("register-first-name", first_name)
        self.type_id("register-last-name", last_name)
        self.type_id("register-email", email)
        self.type_id("register-password", password)

        self.click_id("register-submit")

    def open_verification_link(self):
        self.click_id("verification-link")
        if len(self.driver.window_handles) > 1:
            self.driver.switch_to.window(self.driver.window_handles[-1])