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
    
    # Rimuovo l'open("/admin") perché admin_session ci lascia già lì.
    # Questo evita ricaricamenti inutili che possono destabilizzare React.
    time.sleep(3)
    
    # Scorro fino alla sezione statistiche per essere sicuro che Selenium la veda come "visible"
    admin_page.scroll_to_id("admin-statistics-title")
    admin_page.assert_visible("admin-statistics-title")
    
    time.sleep(3)
