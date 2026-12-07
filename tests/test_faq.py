import allure
import pytest
from data.order_data import FAQ_QUESTION_INDEXES
from pages.main_page import MainPage

@allure.feature('Раздел «Вопросы о важном»')
class TestQuestions:
    @allure.title('Вопрос №{index} открывает свой текст ответа')
    @pytest.mark.parametrize('index', FAQ_QUESTION_INDEXES)
    def test_faq_opens_answer(self, driver, index):
        main_page = MainPage(driver)
        main_page.open_main_page()
        main_page.click_question(index)
        answer = main_page.get_answer_text(index)
        assert answer.strip() != '', 'Ответ должен быть непустым'
