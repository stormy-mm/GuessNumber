from unittest import skip

from django.test import TestCase

from app.models import EnterNumber


class InvitationTest(TestCase):
    """Тест начальной страницы игры"""

    def test_can_click_button(self):
        """Тест: можно кликнуть по кнопке"""
        self.assertEqual(self.client.get("").status_code, 200)

    def test_view_name_button(self):
        """Тест: название кнопки соответствует ожидаемому"""
        self.assertContains(self.client.get(""), "Start the game")

    def test_url_change_if_click_button(self):
        """Тест: меняется URL по клику на кнопку"""
        self.assertContains(self.client.post(""), "/game/")


class GameTest(TestCase):
    """Тест игры"""

    def test_can_access_game(self):
        """Тест: можно получить доступ к игре"""
        self.assertEqual(self.client.get("/game/").status_code, 200)

    @skip("Не реализовано")
    def test_can_enter_number(self):
        """Тест: можно ввести число"""
        self.assertContains(
            self.client.post("/game/", {"user_number": 1}),
            "You entered: 1"
        )
