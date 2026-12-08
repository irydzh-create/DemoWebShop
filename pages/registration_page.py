# Назначение файла — взаимодействие со страницей регистрации по паттерну POM

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import TimeoutException


class RegistrationPage:
    REGISTRATION_NAV_LINK = (By.CSS_SELECTOR,"[href='/register']")
    GENDER_INPUT = (By.CSS_SELECTOR,"input[id='gender-female']")
    FIRST_NAME_INPUT = (By.CSS_SELECTOR,"input[name='FirstName']")
    LAST_NAME_INPUT = (By.CSS_SELECTOR,"input[name='LastName']")
    EMAIL_INPUT = (By.CSS_SELECTOR,"input[name='Email']")
    PASSWORD_INPUT = (By.CSS_SELECTOR,"input[name='Password']")
    CONFIRM_PASSWORD_INPUT = (By.CSS_SELECTOR,"input[name='ConfirmPassword']")
    REGISTRATION_BTN = (By.XPATH,"//input[@value='Register']")
    SIGN_OUT_BTN = (By.XPATH,"//a[text()='Log out']")

    def __init__(self, driver):
        self.driver = driver

    def open_registration_form(self):
        self.driver.find_element(*self.REGISTRATION_NAV_LINK).click()

    def select_gender(self):  # Выбор radio button
        self.driver.find_element(*self.GENDER_INPUT).click()

    def fill_first_name(self,first_name):
        self.driver.find_element(*self.FIRST_NAME_INPUT).clear()
        self.driver.find_element(*self.FIRST_NAME_INPUT).send_keys(first_name)

    def fill_last_name(self,last_name):
        self.driver.find_element(*self.LAST_NAME_INPUT).clear()
        self.driver.find_element(*self.LAST_NAME_INPUT).send_keys(last_name)

    def fill_email(self,email):
        self.driver.find_element(*self.EMAIL_INPUT).clear()
        self.driver.find_element(*self.EMAIL_INPUT).send_keys(email)

    def fill_password(self,password):
        self.driver.find_element(*self.PASSWORD_INPUT).clear()
        self.driver.find_element(*self.PASSWORD_INPUT).send_keys(password)

    def fill_confirm_password(self,password):
        self.driver.find_element(*self.CONFIRM_PASSWORD_INPUT).clear()
        self.driver.find_element(*self.CONFIRM_PASSWORD_INPUT).send_keys(password)

    def submit_registration(self):
        self.driver.find_element(*self.REGISTRATION_BTN).click()

    def is_register(self):  # Проверка успешной регистрации
        try:
            WebDriverWait(self.driver, 5).until(
                expected_conditions.visibility_of_element_located(self.SIGN_OUT_BTN)
            )
            return True
        except TimeoutException:
            return False