import allure
from data.urls import DZEN_URL_PART
from pages.main_page import MainPage


@allure.feature('Логотипы')
class TestLogos:

    @allure.title('Клик на логотип Самоката возвращает на главную')
    def test_samokat_logo_returns_to_main(self, main_page):
        main_page.click_order_button('top')

        main_page.click_samokat_logo()
        assert main_page.is_on_main_page(), 'Логотип не вернул на главную'

    @allure.title('Логотип Яндекса открывает Дзен в новом окне')
    def test_yandex_logo_opens_dzen(self, main_page):
        main_page.click_yandex_logo()
        main_page.switch_to_new_window()

        main_page.wait_url_contains(DZEN_URL_PART)
        assert DZEN_URL_PART in main_page.get_current_url(), 'Дзен не открылся'

