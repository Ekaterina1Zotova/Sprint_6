import allure
import pytest

from data.order_data import FAQ_ANSWERS


@allure.feature('Вопросы о важном')
class TestFaq:

    @allure.title('Открывается правильный текст ответа на вопрос №{index}')
    @pytest.mark.parametrize('index, expected_answer', list(enumerate(FAQ_ANSWERS)))
    def test_faq_opens_correct_answer(self, main_page, index, expected_answer):
        main_page.click_question(index)
        actual_answer = main_page.get_answer_text(index)

        assert actual_answer == expected_answer, (
            f'Текст ответа на вопрос №{index} не совпал с ожидаемым.\n'
            f'Ожидали: {expected_answer!r}\n'
            f'Получили: {actual_answer!r}'
        )
