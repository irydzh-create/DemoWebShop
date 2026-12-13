# Назначение файла — добавление и удаление товара из корзины по паттерну POM

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage


class ProductPage(BasePage):
    ADD_TO_CART_BTN = (By.CSS_SELECTOR, "#add-to-cart-button-22")
    SUCCESS_NOTIFICATION = (By.CSS_SELECTOR, "#bar-notification.success")
    PRODUCT_IN_CART = (By.CSS_SELECTOR, "a.product-name[href='/health']")

    REMOVE_CHECKBOX = (By.XPATH, "//tr[.//a[@href='/health']]//input[@name='removefromcart']")
    UPDATE_CART_BTN = (By.CSS_SELECTOR, "input[name='updatecart']")

    def open_product_page(self):
        self.driver.get("https://demowebshop.tricentis.com/health")

    def add_product_to_cart(self):
        self.click(self.ADD_TO_CART_BTN)
        WebDriverWait(self.driver, 5).until(
            expected_conditions.visibility_of_element_located(self.SUCCESS_NOTIFICATION)
        )

    def open_shopping_cart(self):
        self.driver.get("https://demowebshop.tricentis.com/cart")

    def product_visible(self):
        element = WebDriverWait(self.driver, 5).until(
            expected_conditions.visibility_of_element_located(self.PRODUCT_IN_CART)
        )
        return element.is_displayed()

    def product_count(self):  # Количество найденных элементов конкретного товара
        return len(self.driver.find_elements(*self.PRODUCT_IN_CART))

    def remove_product(self):
        self.click(self.REMOVE_CHECKBOX)
        self.click(self.UPDATE_CART_BTN)

        WebDriverWait(self.driver, 10).until(
            lambda driver: self.product_count() == 0
        )