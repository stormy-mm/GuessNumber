from random import randint

from django.db import models

from app.exceptions import GameOver


class ButtonGame(models.Model):
    """Класс кнопки игры"""
    title = models.CharField(max_length=100, default="Start the game")
    url = models.URLField(default="/game/")


class GuessNumber(models.Model):
    """Класс загадываемого числа"""
    number = models.IntegerField(default=0)

    def save(self, *args, **kwargs):
        if not self.number:  # Если число не задано
            self.number = randint(1, 100)
        super().save(*args, **kwargs)


class Counter(models.Model):
    """Класс счётчика"""
    value = models.IntegerField(default=7)

    def reduce(self):
        """Уменьшает число на единицу"""
        if not self.value:
            raise GameOver("Game over")
        self.value -= 1
        self.save()


class EnterNumber(models.Model):
    """Класс ввода числа"""
    user_number = models.CharField(default="")