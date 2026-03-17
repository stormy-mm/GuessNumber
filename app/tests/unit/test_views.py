from django.utils.html import escape
from django.test import TestCase

from app.models import Game
from app.views import YOU_DID_NOT_GUESS, YOU_WIN, YOU_LOSE, YOUR_NUM_IS_LESS, YOUR_NUM_IS_MORE


class InvitationTest(TestCase):
    """Тест начальной страницы игры"""

    def test_welcome_message(self):
        """Тест: приветственное сообщение"""
        self.assertContains(self.client.get(""), "Welcome to the GuessNumber game page")

    def test_view_name_button(self):
        """Тест: название кнопки соответствует ожидаемому"""
        self.assertContains(self.client.get(""), "Start the game")

    def test_url_change_if_click_button(self):
        """Тест: меняется URL по клику на кнопку"""
        self.assertContains(self.client.post(""), "/game/")


class GameTest(TestCase):
    """Тест игры"""

    def setUp(self):
        """Настройка"""
        self.game = Game.objects.create(secret_number=42)

    def test_can_access_game(self):
        """Тест: можно получить доступ к игре"""
        self.assertEqual(self.client.get("/game/").status_code, 200)

    def test_can_win_game(self):
        """Тест: можно выиграть игру"""

        self.assertContains(
            self.client.post("/game/", {"user_number": 42}),
            YOU_WIN
        )

    def test_can_did_not_guess_the_number(self):
        """Тест: можно не угадать число """

        self.assertContains(
            self.client.post("/game/", {"user_number": 1}),
            escape(YOU_DID_NOT_GUESS)
        )

    def test_can_lose_game(self):
        """Тест: можно проиграть игру и содержит сообщение"""
        for _ in range(self.game.attempts):
            response = self.client.post("/game/", {"user_number": 1})

        self.assertContains(response, YOU_LOSE)

    def test_can_lose_and_see_guess_number(self):
        """Тест: после проигрыша можно увидеть загаданное число"""
        for _ in range(self.game.attempts):
            response = self.client.post("/game/", {"user_number": 1})

        self.assertContains(response, f"Guess number: {self.game.secret_number}")

    def test_after_game_button_start_the_new_game(self):
        """Тест: после игры появляется кнопка 'Start the new game'"""
        response = self.client.post("/game/", {"user_number": 42})
        self.assertContains(response, "Start the new game")

    def test_can_see_much_attempts(self):
        """Тест: можно увидеть количество попыток"""
        self.assertContains(self.client.get("/game/"), f"Attempts: {self.game.attempts}")

    def test_can_see_guess_number(self):
        """Тест: можно увидеть, что компьютер загадал число"""
        self.assertContains(self.client.get("/game/"), "The number is hidden")

    def test_can_see_less_than_guess_number(self):
        """Тест: можно увидеть, что число меньше загаданного"""
        self.assertContains(self.client.post("/game/", {"user_number": 1}), YOUR_NUM_IS_LESS)

    def test_can_see_more_than_guess_number(self):
        """Тест: можно увидеть, что число больше загаданного"""
        self.assertContains(self.client.post("/game/", {"user_number": 100}), YOUR_NUM_IS_MORE)

    def test_attempts_not_negative(self):
        """Тест: количество попыток не может быть отрицательным"""
        for _ in range(self.game.attempts + 1):
            response = self.client.post("/game/", {"user_number": 1})

        self.assertContains(response, "Attempts: 0")