from .base_page import BasePage


class DashboardPage(BasePage):
    def toggle_email_notifications(self):
        self.click_id("profile-email-notifications")

    def is_email_notifications_enabled(self) -> bool:
        element = self.visible_by_id("profile-email-notifications")
        return element.is_selected()

    def save_profile(self):
        self.click_id("profile-save")

    def get_success_message(self) -> str:
        return self.visible_by_id("profile-success").text

    def wait_for_success(self):
        return self.visible_by_id("profile-success")
