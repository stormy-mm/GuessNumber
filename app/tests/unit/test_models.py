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
            for _ in range(self.counter.value):
                self.counter.reduce()

    def test_counter_cannot_negative(self):
        """Тест: счётчик не может быть отрицательным числом"""
        with self.assertRaises(GameOver):
            self.counter.value = 0
            self.counter.reduce()


class EnterNumberModelTest(TestCase):
    """Тест модели ввода числа"""

    def setUp(self):
        """Настройка"""
        self.user_number = EnterNumber()

    def test_can_enter_number(self):
        """Тест: можно ввести число"""
        self.user_number.enter(42)
        self.assertEqual(self.user_number.user_number, 42)

    def test_can_enter_negative(self):
        """Тест: можно ввести отрицательное число"""
        try:
            self.user_number.enter(-42)
        except ValueError:
            self.fail("Не удалось ввести отрицательное число")

    def test_cannot_enter_str(self):
        """Тест: нельзя ввести строку"""
        with self.assertRaises(ValueError):
            self.user_number.enter("42")

    def test_cannot_enter_float(self):
        """Тест: нельзя ввести дробное число"""
        with self.assertRaises(ValueError):
            self.user_number.enter(42.0)


class GuessNumberModelTest(TestCase):
    """Тест модели загаданного числа"""

    def setUp(self):
        """Настройка"""
        self.number = GuessNumber(number=42)

    def test_can_guess_number(self):
        """Тест: загаданное число является ожидаемым"""
        self.assertEqual(self.number.number, 42)

    def test_number_not_change(self):
        """Тест: число не меняется после перезагрузки страницы, если количество попыток не кончилось"""
        self.number.save()
        self.assertEqual(self.number.number, 42)

    def test_number_change(self):
        """Тест: число меняется после перезагрузки страницы, если количество попыток кончилось"""
        counter = Counter()

        try:
            for _ in range(counter.value):
                counter.reduce()
        except GameOver:
            self.number.reset()

        self.assertNotEqual(self.number.number, 42)

    def test_check_number_is_guess(self):
        """Тест: число является загаданным"""
        user_number = EnterNumber()
        user_number.enter(42)
        self.assertTrue(self.number.check_(user_number.user_number))

    def test_number_change_if_enter_num_is_correct(self):
        """Тест: число меняется, если введенное число является загаданным"""
        user_number = EnterNumber()
        user_number.enter(42)
        if self.number.check_(user_number.user_number):
            self.number.reset()
        self.assertNotEqual(self.number.number, 42)