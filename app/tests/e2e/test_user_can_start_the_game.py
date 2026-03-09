import time
from unittest import skip

from .base import FunctionalTest

from selenium import webdriver
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys


class PlayerTest(FunctionalTest):
    """Тест игрока"""

    @skip
    def test_player_can_start_game(self):
        """Игрок может начать игру"""
        # Игрок открывает домашнюю страницу
        self.browser.get(self.live_server_url)

        # Он видит, что шапка сайта содержит название "GuessNumber"
        self.assertIn("GuessNumber", self.browser.title)
        # Также видит описание игры
        self.assertIn("Welcome to the GuessNumber game page! "
                      "Your task is to guess the number that the computer has chosen. "
                      "You can start the game by clicking on the 'Start Game' button. "
                      "If you click on the button, you will see a field where you can enter a number. "
                      "If you guess the number correctly, you will see the message 'You guessed the number!'. "
                      "If you do not guess the number correctly, you will see the message 'You did not guess the number'. "
                      "There are a total of 7 attempts", self.browser.find_element(By.TAG_NAME, "p").text)

        # Игрок видит кнопку "Start the game" под описанием
        self.wait_for(lambda : self.assertEqual(self.browser.find_element(By.TAG_NAME, "a").text,"Start the game"))

    def test_user_see_guess_number(self):
        """Игрок может увидеть страницу игры и увидеть там, что компьютер загадал число"""
        # Игрок открывает страницу игры после нажатия кнопки
        self.browser.get(self.live_server_url)
        self.browser.find_element(By.TAG_NAME, "a").click() # Присутствие проверяется в предыдущем тесте

        # Игрок видит, что шапка сайта содержит название "GuessNumber"
        self.assertIn("GuessNumber", self.browser.title)

        # Также видит, что в адресе страницы содержится /game/
        self.assertIn("/game/", self.browser.current_url)

        # Игрок видит, сколько осталось у него попыток
        # сначала 7
        self.assertIn("7 attempts left", self.browser.find_element(By.TAG_NAME, "p").text)

        # Игрок видит, что компьютер загадал число
        self.assertIn("Guess the number", self.browser.find_element(By.TAG_NAME, "h1").text)

    @skip
    def test_user_can_guess_number(self):
        """Игрок может угадать число"""
        self.browser.get(self.live_server_url + "/game/")

        # Игрок видит поле для ввода числа
        input_box = self.get_item_input_box()
        self.assertIn("Enter a number", input_box.send_keys())
