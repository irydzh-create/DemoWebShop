# Назначение файла — проверка успешной регистрации с генерацией тестовых данных

import random
from faker import Faker
from pages.registration_page import RegistrationPage

fake = Faker()

VALID_PASSWORD = "123456Aa!"


def test_registration_success(driver):
    registration_page = RegistrationPage(driver)
    random_suffix = random.randint(1, 1000000)  # Генерация случайного числа

    registration_page.open_registration_form()
    registration_page.select_gender()
    registration_page.fill_first_name(fake.first_name())
    registration_page.fill_last_name(fake.last_name())
    registration_page.fill_email(f"irydzh_test_{random_suffix}@gmail.com")
    registration_page.fill_password(VALID_PASSWORD)
    registration_page.fill_confirm_password(VALID_PASSWORD)
    registration_page.submit_registration()

    assert registration_page.is_register() is True