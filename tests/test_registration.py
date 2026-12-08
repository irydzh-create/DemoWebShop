# Назначение файла — проверка успешной регистрации нового пользователя

import uuid
from pages.registration_page import RegistrationPage

VALID_PASSWORD = "123456Aa!"


def test_registration_success(driver):
    registration_page = RegistrationPage(driver)

    random_suffix = uuid.uuid4().hex[:8]  # Генерация уникальной части email

    registration_page.open_registration_form()
    registration_page.select_gender()
    registration_page.fill_first_name("Iryna")
    registration_page.fill_last_name("Dzh")
    registration_page.fill_email(f"irydzh_test_{random_suffix}@gmail.com")
    registration_page.fill_password(VALID_PASSWORD)
    registration_page.fill_confirm_password(VALID_PASSWORD)
    registration_page.submit_registration()

    assert registration_page.is_register() is True