# Назначение файла — отслеживание событий Selenium WebDriver

import logging
from selenium.webdriver.support.abstract_event_listener import AbstractEventListener

logger = logging.getLogger(__name__)


class SeleniumEventListener(AbstractEventListener):

    def before_find(self, by, value, driver) -> None:  # Перед поиском элемента
        logger.debug("Webdriver find: by=%s, value=%s", by, value)
        super().before_find(by, value, driver)

    def before_click(self, element, driver) -> None:  # Перед нажатием
        logger.debug("Webdriver click")
        super().before_click(element, driver)

    def before_change_value_of(self, element, driver) -> None:  # Перед изменением значения
        logger.debug("Webdriver change_value")
        super().before_change_value_of(element, driver)

    def on_exception(self, exception, driver) -> None:  # При исключении
        logger.error("Webdriver exception")
        super().on_exception(exception, driver)