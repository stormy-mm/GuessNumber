from unittest import skip
from unittest.mock import patch

from django.test import TestCase


class ButtonGameTest(TestCase):
    """Тест кнопки игры"""

    def test_can_click_button(self):
        """Тест: можно кликнуть по кнопке"""
        self.assertEqual(self.client.get("/").status_code, 200)

    def test_view_name_button(self):
        """Тест: название кнопки соответствует ожидаемому"""
        self.assertContains(self.client.get("/"), "Start the game")

    def test_url_change_if_click_button(self):
        """Тест: меняется URL по клику на кнопку"""
        self.assertContains(self.client.post(""), "/game/")


class GameTest(TestCase):
    """Тест игры"""

    def test_can_access_game(self):
        """Тест: можно получить доступ к игре"""
        self.assertEqual(self.client.get("/game/").status_code, 200)

    @skip
    @patch('app.views.randint')
    def test_number_is_generated(self, mock_randint):
        """Тест: число генерируется компьютером"""
        mock_randint.return_value = 42

        self.client.get('/game/')

        mock_randint.assert_called_once_with(1, 100)