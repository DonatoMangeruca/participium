import time
import pytest
from pages.admin_page import AdminPage


@pytest.mark.e2e
def test_uc13_view_private_statistics(admin_session, base_url):
    """
    UC-13 View private statistics
    1. Administrator navigates to the private statistics section.
    2. System displays public statistics and private charts and tables.
    3. Administrator selects a chart or table.
    """
    driver = admin_session
    admin_page = AdminPage(driver, base_url)
    admin_page.open("/admin")
    time.sleep(2)
    admin_page.assert_visible("admin-statistics-title")
    
    time.sleep(3)
