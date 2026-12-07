from selenium.webdriver.common.by import By


class MainPageLocators:
    SAMOKAT_LOGO = (By.XPATH, './/img[@alt="Scooter"]')
    YANDEX_LOGO = (By.XPATH, './/img[@alt="Yandex"]')

    # Верхняя кнопка «Заказать» — в шапке
    ORDER_BUTTON_TOP = (
        By.XPATH,
        '//div[contains(@class, "Header_Nav")]//button[text()="Заказать"]'
    )

    # Нижняя кнопка «Заказать» — в блоке «Как это работает»
    ORDER_BUTTON_BOTTOM = (
        By.XPATH,
        '//div[contains(@class, "Home_FinishButton")]//button[text()="Заказать"]'
    )

    COOKIE_BUTTON = (By.ID, 'rcc-confirm-button')

    @staticmethod
    def question(index):
        return (By.ID, f'accordion__heading-{index}')

    @staticmethod
    def answer(index):
        return (By.ID, f'accordion__panel-{index}')
