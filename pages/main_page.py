import allure
from data.urls import MAIN_PAGE_URL
from locators.main_page_locators import MainPageLocators as Loc
from pages.base_page import BasePage


class MainPage(BasePage):
    @allure.step('Открываем главную страницу Самоката')
    def open_main_page(self):
        self.go_to(MAIN_PAGE_URL)
        self.accept_cookies()

    @allure.step('Кликаем на вопрос №{index} в «Вопросах о важном»')
    def click_question(self, index):
        self.click(Loc.question(index))

    @allure.step('Получаем текст ответа на вопрос №{index}')
    def get_answer_text(self, index):
        return self.get_text(Loc.answer(index))

    @allure.step('Кликаем кнопку «Заказать» ({position})')
    def click_order_button(self, position):
        locator = Loc.ORDER_BUTTON_TOP if position == 'top' else Loc.ORDER_BUTTON_BOTTOM
        self.click(locator)

    @allure.step('Кликаем на логотип «Самоката»')
    def click_samokat_logo(self):
        self.click(Loc.SAMOKAT_LOGO)

    @allure.step('Кликаем на логотип Яндекса')
    def click_yandex_logo(self):
        self.click(Loc.YANDEX_LOGO)

    @allure.step('Ожидаем, что в адресе появится «{part}»')
    def wait_url_contains(self, part):
        return super().wait_url_contains(part)

    def is_on_main_page(self):
        return self.driver.current_url == MAIN_PAGE_URL

