# Назначение файла — подготовка браузера и предусловий для тестов

import pytest
from selenium import webdriver
from pages.add_product_page import ProductPage


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.maximize_window()
    driver.get("https://demowebshop.tricentis.com/")
    yield driver
    driver.quit()


@pytest.fixture
def ensure_product_in_cart(driver):  # Подготовка предусловия для удаления
    product_page = ProductPage(driver)

    product_page.open_product_page()
    product_page.add_product_to_cart()
    product_page.open_shopping_cart()

    assert product_page.product_visible()

    return driver