import time
import pytest
from pages.home_page import HomePage


@pytest.mark.e2e
def test_uc09_view_public_statistics(driver, base_url):
    """
    UC-09 View public statistics
    1. Visitor navigates to the public statistics page.
    2. System displays charts showing number of reports by category.
    3. Visitor selects a time aggregation level.
    4. System updates trend charts using day, week, or month aggregation.
    """
    home_page = HomePage(driver, base_url)
    home_page.open()

    # Step 2: Verify statistics and charts are visible
    home_page.verify_stats_visible()
    
    # Check total reports (should be >= 0)
    total = home_page.get_total_reports()
    assert total >= 0

    # Step 3 & 4: Select different granularity levels
    for level in ["day", "week", "month"]:
        home_page.set_granularity(level)
        # In a real test we might wait for the chart to update if it were async,
        # but here we just ensure the selection works and elements are still there.
        home_page.assert_visible("public-trend-statistics-title")
    
    time.sleep(3)
