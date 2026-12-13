# Назначение файла — проверка успешного удаления товара из корзины
from pages.add_product_page import ProductPage


def test_remove_product_success(ensure_product_in_cart):
    product_page = ProductPage(ensure_product_in_cart)
    product_page.remove_product()

    assert product_page.product_count() == 0