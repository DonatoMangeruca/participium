from pages.login_page import LoginPage


def test_uc16_logout_success(driver, base_url):
    login_page = LoginPage(driver, base_url)

    login_page.login("citizen@example.com", "Citizen123!")
    login_page.assert_visible("app-shell")

    login_page.click_id("logout-button")

    login_page.assert_login_form_visible()

    driver.get(f"{base_url}/dashboard")

    login_page.assert_login_form_visible()
    

def test_uc16_logout_expired_session(driver, base_url):
    driver.get(f"{base_url}/dashboard")

    login_page = LoginPage(driver, base_url)
    login_page.assert_login_form_visible()