from django.test import TestCase

from app.models import ButtonGame, Counter, EnterNumber, GuessNumber
from app.exceptions import GameOver


class ButtonGameModelTest(TestCase):
    """Тест модели кнопки"""

    def setUp(self):
        """Настройка"""
        self.button = ButtonGame()

    def test_default_text(self):
        """Тест: используется текст по умолчанию"""
        self.assertEqual(self.button.title, "Start the game")

    def test_default_url(self):
        """Тест: используется URL по умолчанию"""
        self.assertEqual(self.button.url, "/game/")

    # TODO: Добавить тест для стиля


class CounterModelTest(TestCase):
    """Тест счётчика"""

    def setUp(self):
        """Настройка"""
        self.counter = Counter()

    def test_default_value(self):
        """Тест: используется значение по умолчанию"""
        self.assertEqual(self.counter.value, 7)

    def test_counter_is_reduced_by_one(self):
        """Тест: счётчик уменьшается на один при неудачной попытке"""
        self.counter.reduce()
        self.assertEqual(self.counter.value, 6)

    def test_number_reaches_zero(self):
        """Тест: ошибка, если количество попыток кончилось"""
        with self.assertRaises(GameOver):
            for _ in range(8):
                self.counter.reduce()


class EnterNumberModelTest(TestCase):
    """Тест модели ввода числа"""

    def test_can_enter_number(self):
        """Тест: можно ввести число"""
        self.assertEqual(EnterNumber(user_number="50").user_number, "50")

    def test_attempt_reduced_by_one_if_number_is_wrong(self):
        """Тест: попытка уменьшается на один, если число неверно"""
        counter = Counter()
        number = GuessNumber(number=42)
        if EnterNumber(user_number=34) != number:
            counter.reduce()
        self.assertEqual(counter.value, 6)


class GuessNumberModelTest(TestCase):
    """Тест модели загаданного числа"""

    def test_can_guess_number(self):
        """Тест: загаданное число является ожидаемым"""
        self.assertEqual(GuessNumber(number=42).number, 42)

    def test_number_not_change(self):
        """Тест: число не меняется после перезагрузки страницы, если количество попыток не кончилось"""
        number = GuessNumber(number=42)
        number.save()
        self.assertEqual(number.number, 42)


