from selenium.common import NoSuchElementException

from .base import FunctionalTest

from selenium.webdriver.common.by import By

from ...models import Game


class PlayerTest(FunctionalTest):
    """Тест игрока"""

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
                      "There are a total of 7 attempts", self.get_result_text("p"))

        # Игрок видит кнопку "Start the game" под описанием
        self.assertEqual(self.get_result_text("a"),"Start the game")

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
        self.assertIn("Attempts: 7", self.get_result_text("p"))

        # Игрок видит, что компьютер загадал число
        self.assertIn("The number is hidden", self.get_result_text("h1"))

    def test_user_can_guess_number(self):
        """Игрок может угадать число"""
        self.browser.get(self.live_server_url + "/game/")
        Game.objects.create(secret_number=42)

        # Игрок видит поле для ввода числа
        label = self.browser.find_element(By.CSS_SELECTOR, 'label[for="id_user_number"]')
        self.assertEqual(label.text, "Enter a number:")
        # Игрок вводит число
        self.enter_number(1)

        # Игрок видит, что его число неверное
        self.assertIn("You didn't guess the number", self.get_result_text("h2"))

        # Далее он вводит снова другое число и оно оказывается верным
        self.enter_number(42)

        # Игрок видит, что его число верное
        self.assertIn("You win!", self.get_result_text("h2"))

    def test_user_can_see_less_or_more_than_guess_number(self):
        """Игрок может увидеть, что его число больше или меньше загаданного"""
        self.browser.get(self.live_server_url + "/game/")
        Game.objects.create(secret_number=42)

        # Игрок вводит число
        self.enter_number(1)

        # Игрок видит, что его число меньше загаданного
        self.assertIn("Your number is less", self.get_result_text("h2"))

        # Далее он вводит снова другое число и оно оказывается больше загаданного
        self.enter_number(100)

        # Игрок видит, что его число больше загаданного
        self.assertIn("Your number is more", self.get_result_text("h2"))

    def test_user_cannot_resume_game_if_attempts_are_over(self):
        """Игрок не может продолжить игру, если у него закончились попытки"""
        self.browser.get(self.live_server_url + "/game/")
        Game.objects.create(secret_number=42)

        # Игрок вводит число семь раз
        for _ in range(7):
            self.enter_number(1)

        # Игрок видит, что игра закончилась и он не может продолжить игру
        self.assertIn("You lose", self.get_result_text("h2"))

        # Он не видит поле для ввода
        try:
            self.browser.find_element(By.ID, "id_user_number")
            self.fail("Элемент найден, хотя должен отсутствовать")
        except NoSuchElementException:
            pass

        # И ничего не происходит. По-прежнему ноль попыток
        self.assertIn("Attempts: 0", self.get_result_text("p"))

