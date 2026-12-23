# Назначение файла — взаимодействие со страницей авторизации по паттерну POM

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import TimeoutException
import logging

from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class LoginPage(BasePage):
    LOGIN_NAV_LINK = (By.CSS_SELECTOR, "[href='/login']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='Email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='Password']")
    LOGIN_BTN = (By.XPATH, "//input[@value='Log in']")
    SIGN_OUT_BTN = (By.XPATH, "//a[text()='Log out']")

    def open_login_form(self):
        logger.info("Opening login form")
        self.click(self.LOGIN_NAV_LINK)

    def fill_email(self, email):
        self.fill(self.EMAIL_INPUT, email)

    def fill_password(self, password):
        self.fill(self.PASSWORD_INPUT, password)

    def submit_login(self):
        self.click(self.LOGIN_BTN)

    def is_logged_in(self):
        try:
            WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(self.SIGN_OUT_BTN)
            )
            return True
        except TimeoutException:
            return False