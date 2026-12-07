import allure
import pytest
from data.order_data import ORDER_DATA
from pages.main_page import MainPage
from pages.order_page import OrderPage


@allure.feature('Оформление заказа')
class TestOrder:

    @allure.title('Позитивный сценарий: кнопка «{entry_point}», набор {order_data[name]}')
    @pytest.mark.parametrize('entry_point, order_data', [
        ('top', ORDER_DATA[0]),
        ('bottom', ORDER_DATA[1]),
    ], ids=['верх страницы, набор 1', 'низ страницы, набор 2'])
    def test_positive_order_flow(self, driver, entry_point, order_data):
        main_page = MainPage(driver)
        order_page = OrderPage(driver)

        main_page.open_main_page()
        main_page.click_order_button(entry_point)

        order_page.fill_personal_info(order_data)
        order_page.fill_rent_info(order_data)
        order_page.confirm_order()

        assert order_page.is_success_modal_visible(), 'Окно об успешном заказе не появилось'

