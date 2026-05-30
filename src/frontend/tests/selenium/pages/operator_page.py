from pages.base_page import BasePage

class OperatorPage(BasePage):
    def open(self):
        super().open("/operator")

    def assign_report(self, report_id):
        button = f"pending-report-assign-{report_id}"
        self.assert_visible(f"pending-report-assign-{report_id}")
        self.click_id(button)
    
    def modify_report_status(self, report_id, new_status, note):
        button = f"assigned-report-update-{report_id}"
        note_field = f"assigned-report-note-{report_id}"
        report_status = f"assigned-report-status-{report_id}"

        self.type_id(note_field, note)
        self.select_id(report_status, new_status)
        self.click_id(button)

    def inspect_report(self, report_id):
        button = f"assigned-report-row-{report_id}-open-detail"
        self.click_id(button)
        self.assert_visible("report-detail-summary-section")

    def assert_assigned(self, report_id):
        self.assert_visible(f"assigned-report-row-{report_id}")