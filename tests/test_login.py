# Назначение файла — проверка успешной авторизации пользователя

from pages.login_page import LoginPage

VALID_EMAIL = "irydzh26@gm.com"
VALID_PASSWORD = "123456Aa!"


def test_login_success(driver):
    login_page = LoginPage(driver)

    login_page.open_login_form()
    login_page.fill_email(VALID_EMAIL)
    login_page.fill_password(VALID_PASSWORD)
    login_page.submit_login()

    assert login_page.is_logged_in() is True