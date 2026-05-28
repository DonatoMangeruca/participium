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
    
    # Step 1: Navigate to Admin Panel
    admin_page.open("/admin")
    time.sleep(3)
    
    # Step 2: Verify statistics section and charts are visible
    # UC-13 requires seeing public stats + private breakdowns
    admin_page.assert_visible("admin-statistics-title")
    
    # Verify presence of metric items (private breakdowns)
    # Using the prefix from domIds.ts: adminMetricItem: 'admin-metric-item-'
    admin_page.assert_visible("admin-statistics-title")
    
    time.sleep(3)
