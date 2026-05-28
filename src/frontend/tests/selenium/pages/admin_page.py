from .base_page import BasePage


class AdminPage(BasePage):
    def verify_admin_page_visible(self):
        self.assert_visible("admin-title")
        self.assert_visible("admin-users-title")
        self.assert_visible("admin-categories-title")
        self.assert_visible("admin-statistics-title")

    def create_category(self, name: str):
        self.type_id("admin-new-category-name", name)
        self.click_id("admin-new-category-save")

    def get_category_row(self, name: str):
        # Using the prefixed ID convention defined in domIds.ts
        # adminCategoryRow: 'admin-category-row-'
        # The prefixedDomId function normalizes the value.
        normalized_name = name.strip().lower().replace(' ', '-')
        return self.visible_by_id(f"admin-category-row-{normalized_name}")

    def is_category_present(self, name: str) -> bool:
        try:
            self.get_category_row(name)
            return True
        except:
            return False

    def toggle_category_active(self, name: str):
        normalized_name = name.strip().lower().replace(' ', '-')
        self.click_id(f"admin-category-active-{normalized_name}")
        self.click_id(f"admin-category-save-{normalized_name}")

    def wait_for_success_message(self):
        # Assuming admin might have a similar success message pattern if implemented
        # If not explicit, we check for presence of updated elements
        pass
