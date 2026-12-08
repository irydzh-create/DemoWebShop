# Назначение файла — подготовка браузера для тестов

import pytest
from selenium import webdriver


@pytest.fixture
def driver():
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.maximize_window()
    driver.get("https://demowebshop.tricentis.com/")
    yield driver  # Передача браузера в тест
    driver.quit()