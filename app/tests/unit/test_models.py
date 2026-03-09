from django.test import TestCase

from app.models import ButtonGame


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