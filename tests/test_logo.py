import allure
from pages.main_page import MainPage

@allure.feature('Логотипы')
class TestLogos:

    @allure.title('Клик на логотип Самоката возвращает на главную')
    def test_samokat_logo_returns_to_main(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.click_order_button('top')

        main_page.click_samokat_logo()
        assert main_page.is_on_main_page(), 'Логотип не вернул на главную'

    @allure.title('Логотип Яндекса открывает Дзен в новом окне')
    def test_yandex_logo_opens_dzen(self, driver):
        main_page = MainPage(driver)

        main_page.open_main_page()
        main_page.click_yandex_logo()

        driver.switch_to.window(driver.window_handles[-1])
        main_page.wait_url_contains('dzen')
        assert 'dzen.ru' in driver.current_url, 'Дзен не открылся'
