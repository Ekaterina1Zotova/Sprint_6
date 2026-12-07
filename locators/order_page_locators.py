from selenium.webdriver.common.by import By


class OrderPageLocators:
    # Блок «Для кого самокат»
    NAME_INPUT = (By.XPATH, '//input[@placeholder="* Имя"]')
    SURNAME_INPUT = (By.XPATH, '//input[@placeholder="* Фамилия"]')
    ADDRESS_INPUT = (By.XPATH, '//input[@placeholder="* Адрес: куда привезти заказ"]')
    METRO_INPUT = (By.XPATH, '//input[@placeholder="* Станция метро"]')
    PHONE_INPUT = (By.XPATH, '//input[contains(@placeholder, "Телефон")]')
    NEXT_BUTTON = (By.XPATH, '//button[text()="Далее"]')

    # Блок «Про аренду»
    DATE_INPUT = (By.XPATH, '//input[contains(@placeholder, "привезти самокат")]')
    RENTAL_PERIOD_DROPDOWN = (By.CLASS_NAME, 'Dropdown-root')
    COMMENT_INPUT = (By.XPATH, '//input[@placeholder="Комментарий для курьера"]')
    ORDER_BUTTON = (By.XPATH, '//button[contains(@class, "Button_Middle") and text()="Заказать"]')

    # Подтверждение и окно успеха
    CONFIRM_BUTTON = (By.XPATH, '//button[contains(@class, "Button_Middle") and normalize-space()="Да"]')
    SUCCESS_HEADER = (By.XPATH, '//div[contains(@class, "Order_ModalHeader") and contains(., "Заказ оформлен")]')


    # Динамические локаторы — методы, возвращающие готовый кортеж
    @staticmethod
    def metro_suggestion(station):
        return (By.XPATH, f'//li[contains(@class, "select-search__row") and normalize-space()="{station}"]')

    @staticmethod
    def rental_option(period):
        return (By.XPATH, f'//div[@class="Dropdown-option" and text()="{period}"]')

    @staticmethod
    def color_checkbox(color):
        return (By.ID, color)
