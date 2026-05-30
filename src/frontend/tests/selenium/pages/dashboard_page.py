from pages.base_page import BasePage
from selenium.webdriver.common.by import By

class DashboardPage(BasePage):
    def open(self):
        super().open("/dashboard")
    
    def open_report(self, report_id):
        button = f"my-report-row-{report_id}-open-link"
        self.assert_visible(button)
        self.click_id(button)
        self.assert_visible("report-detail-summary-section")

    def send_message(self, message_body):
        self.assert_visible("report-message-body")
        self.type_id("report-message-body", message_body)
        self.click_id("report-message-submit")

    def get_messages(self):
        elements = self.driver.find_elements(
            By.XPATH,
            "//*[starts-with(@id,'message-item-') and contains(@id,'-body')]"
        )
        return [e.text for e in elements]

    def get_notifications(self):
        self.assert_visible("notifications-card")
        notifications = self.driver.find_elements(
            By.XPATH,
            "//li[starts-with(@id, 'notification-item-')]"
        )
        
        results = []

        for notification in notifications:
            base_id = notification.get_attribute("id")
            title = notification.find_element(
                By.ID,
                f"{base_id}-title"
            ).text
            body = notification.find_element(
                By.ID,
                f"{base_id}-body"
            ).text
            results.append({
                "id": base_id,
                "title": title,
                "body": body
            })
        
        return results
