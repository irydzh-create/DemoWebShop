# Назначение файла — взаимодействие со страницей регистрации по паттерну POM

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import TimeoutException
import logging

from pages.base_page import BasePage

logger = logging.getLogger(__name__)


class RegistrationPage(BasePage):
    REGISTRATION_NAV_LINK = (By.CSS_SELECTOR, "[href='/register']")
    GENDER_INPUT = (By.CSS_SELECTOR, "input[id='gender-female']")
    FIRST_NAME_INPUT = (By.CSS_SELECTOR, "input[name='FirstName']")
    LAST_NAME_INPUT = (By.CSS_SELECTOR, "input[name='LastName']")
    EMAIL_INPUT = (By.CSS_SELECTOR, "input[name='Email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='Password']")
    CONFIRM_PASSWORD_INPUT = (By.CSS_SELECTOR, "input[name='ConfirmPassword']")
    REGISTRATION_BTN = (By.XPATH, "//input[@value='Register']")
    SIGN_OUT_BTN = (By.XPATH, "//a[text()='Log out']")

    def open_registration_form(self):
        logger.info("Opening registration form")
        self.click(self.REGISTRATION_NAV_LINK)

    def select_gender(self):
        self.click(self.GENDER_INPUT)

    def fill_first_name(self, first_name):
        self.fill(self.FIRST_NAME_INPUT, first_name)

    def fill_last_name(self, last_name):
        self.fill(self.LAST_NAME_INPUT, last_name)

    def fill_email(self, email):
        self.fill(self.EMAIL_INPUT, email)

    def fill_password(self, password):
        self.fill(self.PASSWORD_INPUT, password)

    def fill_confirm_password(self, password):
        self.fill(self.CONFIRM_PASSWORD_INPUT, password)

    def submit_registration(self):
        self.click(self.REGISTRATION_BTN)

    def is_register(self):
        try:
            WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(self.SIGN_OUT_BTN)
            )
            return True
        except TimeoutException:
            return False