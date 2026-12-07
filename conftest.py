import allure
import pytest
from selenium import webdriver

from pages.main_page import MainPage


@pytest.fixture
def driver():
    driver = webdriver.Firefox()
    driver.maximize_window()
    yield driver
    driver.quit()


@allure.step('Открываем главную страницу Самоката')
@pytest.fixture
def main_page(driver):
    page = MainPage(driver)
    page.open_main_page()
    return page
