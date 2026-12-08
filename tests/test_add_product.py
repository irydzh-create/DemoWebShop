# Назначение файла — проверка успешного добавления товара в корзину
from pages.add_product_page import ProductPage


def test_add_product_success(driver):
    product_page = ProductPage(driver)

    product_page.open_product_page()
    product_page.add_product_to_cart()
    product_page.open_shopping_cart()

    assert product_page.product_visible()