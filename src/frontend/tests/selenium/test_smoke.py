def test_homepage_loads(driver, base_url):
    driver.get(base_url)

    assert "Participium" in driver.title