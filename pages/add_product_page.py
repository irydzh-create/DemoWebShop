# Назначение файла — добавление товара в корзину по паттерну POM

from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions
from selenium.webdriver.support.wait import WebDriverWait
from pages.base_page import BasePage


class ProductPage(BasePage):
    ADD_TO_CART_BTN = (By.CSS_SELECTOR,"#add-to-cart-button-22")
    SUCCESS_NOTIFICATION = (By.CSS_SELECTOR,"#bar-notification.success")
    PRODUCT_IN_CART = (By.CSS_SELECTOR,"a.product-name[href='/health']")

    def open_product_page(self):
        self.driver.get("https://demowebshop.tricentis.com/health")

    def add_product_to_cart(self):
        self.click(self.ADD_TO_CART_BTN)
        WebDriverWait(self.driver, 5).until(  # Ожидание успешного добавления товара
            expected_conditions.visibility_of_element_located(self.SUCCESS_NOTIFICATION)
        )

    def open_shopping_cart(self):
        self.driver.get("https://demowebshop.tricentis.com/cart")

    def product_visible(self):  # Проверка наличия товара в корзине
        element = WebDriverWait(self.driver, 5).until(
            expected_conditions.visibility_of_element_located(self.PRODUCT_IN_CART)
        )
        return element.is_displayed()