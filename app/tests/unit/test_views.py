from unittest import skip

from django.test import TestCase

from app.exceptions import GameOver
from app.models import Game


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

    def test_can_access_game(self):
        """Тест: можно получить доступ к игре"""
        self.assertEqual(self.client.get("/game/").status_code, 200)

    def test_can_win_game(self):
        """Тест: можно выиграть игру"""
        Game.objects.create(secret_number=42)

        self.assertContains(
            self.client.post("/game/", {"user_number": 42}),
            "You win!"
        )

    def test_can_did_not_guess_the_number(self):
        """Тест: можно не угадать число """
        Game.objects.create(secret_number=42)

        self.assertContains(
            self.client.post("/game/", {"user_number": 1}),
            "You didn't guess the number."
        )

    def test_can_lose_game(self):
        """Тест: можно проиграть игру и содержит сообщение"""
        game = Game.objects.create(secret_number=42)

        with self.assertRaises(GameOver):
            for _ in range(game.attempts):
                response = self.client.post("/game/", {"user_number": 1})

        self.assertContains(response,"You lose!")

    def test_can_lose_and_see_guess_number(self):
        """Тест: после проигрыша можно увидеть загаданное число"""
        game = Game.objects.create(secret_number=42)

        with self.assertRaises(GameOver):
            for _ in range(game.attempts):
                response = self.client.post("/game/", {"user_number": 1})

        self.assertContains(response, f"Guess number: {game.secret_number}")

    def test_after_game_button_start_the_new_game(self):
        """Тест: после игры появляется кнопка 'Start the new game'"""
        Game.objects.create(secret_number=42)
        response = self.client.post("/game/", {"user_number": 42})
        self.assertContains(response, "Start the new game")