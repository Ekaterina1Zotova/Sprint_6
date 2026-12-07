import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from selenium.common.exceptions import ElementClickInterceptedException


class BasePage:
    def __init__(self, driver):
        self.driver = driver

    @allure.step('Открываем страницу по адресу {url}')
    def go_to(self, url):
        self.driver.get(url)

    @allure.step('Ожидаем видимости элемента')
    def wait_for_visible(self, locator, timeout=5):
        return WebDriverWait(self.driver, timeout).until(
            EC.visibility_of_element_located(locator)
        )

    @allure.step('Кликаем по элементу {locator}')
    def click(self, locator, timeout=5):
        element = WebDriverWait(self.driver, timeout).until(
            EC.element_to_be_clickable(locator)
        )
        self.driver.execute_script("arguments[0].scrollIntoView({block: 'center'});", element)
        try:
            element.click()
        except ElementClickInterceptedException:
            self.driver.execute_script('arguments[0].click();', element)

    @allure.step('Принимаем куки, если баннер показан')
    def accept_cookies(self):
        try:
            self.click((By.ID, 'rcc-confirm-button'), timeout=3)
        except Exception:
            pass  # баннер не показан — продолжаем

    @allure.step('Ожидаем, что в адресе появится «{part}»')
    def wait_url_contains(self, part, timeout=10):
        return WebDriverWait(self.driver, timeout).until(
            EC.url_contains(part)
        )

    @allure.step('Вводим текст в поле')
    def set_text(self, locator, text, timeout=5):
        element = self.wait_for_visible(locator, timeout)
        element.clear()
        element.send_keys(text)
        return element

    @allure.step('Получаем текст элемента')
    def get_text(self, locator, timeout=5):
        return self.wait_for_visible(locator, timeout).text

    @allure.step('Проверяем видимость элемента')
    def is_visible(self, locator, timeout=5):
        return self.wait_for_visible(locator, timeout).is_displayed()

    @allure.step('Переключаемся на последнюю открытую вкладку')
    def switch_to_new_window(self):
        self.driver.switch_to.window(self.driver.window_handles[-1])

    @allure.step('Получаем текущий адрес страницы')
    def get_current_url(self):
        return self.driver.current_url
