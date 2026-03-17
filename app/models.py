from random import randint

from django.db import models

from app.exceptions import GameOver


# Основано на принципе Rich Model
class Game(models.Model):
    """Модель игры"""
    secret_number = models.IntegerField(null=True)
    attempts = models.IntegerField(default=7)

    def save(self, *args, **kwargs) -> None:
        """Сохраняет число"""
        if self.secret_number is None:  # Если число не задано
            self.secret_number = randint(1, 100)
        super().save(*args, **kwargs)

    def check_guess(self, guess: int) -> bool:
        """Проверяет число"""
        return guess == self.secret_number

    def reduce_attempt(self):
        """Отнимает попытку"""
        self.attempts -= 1
        if self.attempts <= 0:
            raise GameOver("You lose!")
        self.save()

    def reset(self) -> None:
        """Сбрасывает число"""
        self.secret_number = None
        self.save()

    def check_volume(self, num: int) -> bool:
        """Проверяет, больше или меньше пользовательское число
        Если больше, то возвращает True, иначе False"""
        return num > self.secret_number


class ButtonGame(models.Model):
    """Класс кнопки игры"""
    title = models.CharField(max_length=100, default="Start the game")
    url = models.URLField(default="/game/")