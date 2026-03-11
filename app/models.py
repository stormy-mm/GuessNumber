from random import randint

from django.db import models

from app.exceptions import GameOver


class ButtonGame(models.Model):
    """Класс кнопки игры"""
    title = models.CharField(max_length=100, default="Start the game")
    url = models.URLField(default="/game/")


class GuessNumber(models.Model):
    """Класс загадываемого числа"""
    number = models.IntegerField(null=True)

    def save(self, *args, **kwargs) -> None:
        """Сохраняет число"""
        if not self.number:  # Если число не задано
            self.number = randint(1, 100)
        super().save(*args, **kwargs)

    def reset(self) -> None:
        """Сбрасывает число"""
        self.number = None
        self.save()

    def check_(self, number: int) -> bool:
        """Проверяет число"""
        return self.number == number


class Counter(models.Model):
    """Класс счётчика"""
    value = models.IntegerField(default=7)

    def reduce(self) -> None:
        """Уменьшает число на единицу"""
        self.value -= 1
        self.save()
        if self.value <= 0:
            raise GameOver("Game over")


class EnterNumber(models.Model):
    """Класс ввода числа"""
    user_number = models.IntegerField(null=True)

    def enter(self, number: int) -> None:
        """Ввод числа"""
        if not isinstance(number, int):
            raise ValueError("Number must be an integer")
        self.user_number = number
        self.save()