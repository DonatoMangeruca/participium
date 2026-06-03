import time
import pytest
from pages.dashboard_page import DashboardPage


@pytest.mark.e2e
def test_uc15_manage_citizen_profile(citizen_session, base_url):
    """
    UC-15 Manage citizen profile
    1. Citizen opens the profile settings area.
    2. System displays current email notification preference.
    3. Citizen updates the desired preference.
    4. System validates and saves the updated profile.
    """
    driver = citizen_session
    dashboard_page = DashboardPage(driver, base_url)
    
    # Step 1: Navigate to profile settings (Dashboard)
    dashboard_page.open("/dashboard")
    
    # Step 2: Verify current preference (already done by visible_by_id in helpers if needed)
    initial_state = dashboard_page.is_email_notifications_enabled()
    
    # Step 3: Update preference
    dashboard_page.toggle_email_notifications()
    new_state = dashboard_page.is_email_notifications_enabled()
    assert new_state != initial_state
    
    # Step 4: Save and verify
    dashboard_page.save_profile()
    
    # Verify success message
    success_msg = dashboard_page.get_success_message().lower()
    assert "success" in success_msg or "updated" in success_msg
    
    # Refresh and verify persistence
    dashboard_page.open("/dashboard")
    final_state = dashboard_page.is_email_notifications_enabled()
    assert final_state == new_state
    
    time.sleep(3)
