from selenium.webdriver.common.by import By


class MainPageLocators:
    SAMOKAT_LOGO = (By.XPATH, './/img[@alt="Scooter"]')
    YANDEX_LOGO = (By.XPATH, './/img[@alt="Yandex"]')
    ORDER_BUTTON_TOP = (By.XPATH, '(//button[text()="Заказать"])[1]')
    ORDER_BUTTON_BOTTOM = (By.XPATH, '(//button[text()="Заказать"])[2]')
    COOKIE_BUTTON = (By.ID, 'rcc-confirm-button')

    @staticmethod
    def question(index):
        return (By.ID, f'accordion__heading-{index}')

    @staticmethod
    def answer(index):
        return (By.ID, f'accordion__panel-{index}')
