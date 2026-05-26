import uuid

from pages.registration_page import RegistrationPage


def test_uc01_register_new_citizen_success(driver, base_url):
    email = f"citizen_{uuid.uuid4().hex[:8]}@example.com"
    username = f"user_{uuid.uuid4().hex[:8]}"

    registration_page = RegistrationPage(driver, base_url)

    registration_page.register(
        username=username,
        first_name="Rebecca",
        last_name="Laurenti",
        email=email,
        password="Citizen123!",
    )

    registration_page.assert_visible("register-success")