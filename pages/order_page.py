import allure
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.wait import WebDriverWait
from locators.order_page_locators import OrderPageLocators as Loc
from pages.base_page import BasePage
from selenium.common.exceptions import TimeoutException


class OrderPage(BasePage):
    @allure.step('Заполняем блок «Для кого самокат»')
    def fill_personal_info(self, data):
        self.set_text(Loc.NAME_INPUT, data['name'])
        self.set_text(Loc.SURNAME_INPUT, data['surname'])
        self.set_text(Loc.ADDRESS_INPUT, data['address'])
        self.select_metro(data['metro'])
        self.set_text(Loc.PHONE_INPUT, data['phone'], timeout=10)
        self.click(Loc.NEXT_BUTTON)

    @allure.step('Выбираем станцию метро «{station}»')
    def select_metro(self, station):
        for attempt in range(2):
            self.set_text(Loc.METRO_INPUT, station)
            try:
                suggestion = WebDriverWait(self.driver, 10).until(
                    EC.visibility_of_element_located(Loc.metro_suggestion(station))
                )
                suggestion.click()
                return
            except TimeoutException:
                if attempt == 1:
                    raise

    @allure.step('Заполняем блок «Про аренду»')
    def fill_rent_info(self, data):
        date_input = self.set_text(Loc.DATE_INPUT, data['date'])
        date_input.send_keys(Keys.ENTER)
        self.click(Loc.RENTAL_PERIOD_DROPDOWN)
        self.click(Loc.rental_option(data['period']))
        self.click(Loc.color_checkbox(data['color']))
        self.set_text(Loc.COMMENT_INPUT, data['comment'])
        self.click(Loc.ORDER_BUTTON)

    @allure.step('Подтверждаем заказ кнопкой «Да»')
    def confirm_order(self):
        self.click(Loc.CONFIRM_BUTTON)

    @allure.step('Проверяем окно «Заказ оформлен»')
    def is_success_modal_visible(self):
        return self.is_visible(Loc.SUCCESS_HEADER, timeout=10)
