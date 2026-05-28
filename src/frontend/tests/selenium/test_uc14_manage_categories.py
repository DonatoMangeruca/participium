import time
import pytest
from pages.admin_page import AdminPage

@pytest.mark.e2e
def test_uc14_manage_categories(admin_session, base_url):
    """
    UC-14 Manage categories and configuration
    1. Administrator navigates to the configuration section.
    2. System displays current categories.
    3. Administrator performs a configuration change (create category).
    4. System validates and saves.
    """
    driver = admin_session
    admin_page = AdminPage(driver, base_url)
    admin_page.open("/admin")
    time.sleep(3)
    admin_page.assert_visible("admin-categories-title")
    new_cat_name = f"Test Category {int(time.time())}"
    admin_page.create_category(new_cat_name)
    time.sleep(3)
    
    assert new_cat_name in driver.page_source, f"Errore: Categoria '{new_cat_name}' non trovata."