# Назначение файла — подготовка браузера, логирование и скриншоты при ошибках

from datetime import datetime
import re
from pathlib import Path

import pytest
from selenium import webdriver
import logging

from selenium.webdriver.support.event_firing_webdriver import EventFiringWebDriver

from pages.add_product_page import ProductPage
from utils.logger_config import configure_logger
from utils.selenium_listener import SeleniumEventListener

configure_logger()
logger = logging.getLogger(__name__)
SCREENSHOTS_DIR = Path(__file__).parent / "screenshots"


@pytest.fixture(scope="function")
def driver():
    logger.info("Start driver")
    driver = webdriver.Chrome()
    driver.implicitly_wait(10)
    driver.maximize_window()
    driver.get("https://demowebshop.tricentis.com/")

    yield EventFiringWebDriver(driver, SeleniumEventListener())  # Подключение Listener

    logger.info("End driver")
    driver.quit()


@pytest.hookimpl(hookwrapper=True)
def pytest_runtest_makereport(item, call):  # Получение результата теста
    outcome = yield
    report = outcome.get_result()
    setattr(item, "rep_" + report.when, report)


@pytest.fixture(autouse=True)
def save_screenshot_on_failure(request, driver):  # Автоматический скриншот
    yield

    setup_report = getattr(request.node, "rep_setup", None)
    call_report = getattr(request.node, "rep_call", None)
    failed = (setup_report and setup_report.failed) or (call_report and call_report.failed)

    if not failed:
        return

    SCREENSHOTS_DIR.mkdir(exist_ok=True)

    timestamp = datetime.now().strftime("%Y%m%d-%H%M%S")
    safe_test_name = re.sub(r'[<>:"/\\|?*]', '_', request.node.name)
    filename = f"{safe_test_name}_{timestamp}.png"
    screenshot_path = SCREENSHOTS_DIR / filename

    logger.error("Test failed: %s", request.node.nodeid)
    if driver.save_screenshot(str(screenshot_path)):
        logger.info("Screenshot saved: %s", screenshot_path)


@pytest.fixture(scope="function")
def ensure_product_in_cart(driver):  # Предусловие для удаления товара
    product_page = ProductPage(driver)

    logger.info("Preparing product in shopping cart")

    product_page.open_product_page()
    product_page.add_product_to_cart()
    product_page.open_shopping_cart()

    assert product_page.product_visible()

    return driver