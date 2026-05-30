from .base_page import BasePage


class HomePage(BasePage):
    def get_total_reports(self) -> int:
        element = self.visible_by_id("public-total-reports-value")
        return int(element.text)

    def set_granularity(self, value: str):
        """Sets granularity: 'day', 'week', or 'month'"""
        self.select_by_value("public-stat-granularity", value)

    def verify_stats_visible(self):
        self.assert_visible("public-statistics-title")
        self.assert_visible("public-category-statistics-title")
        self.assert_visible("public-trend-statistics-title")
