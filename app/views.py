from random import randint

from django.shortcuts import render
from .models import ButtonGame


def invitation(request):
    """Представление приглашения"""
    button = ButtonGame.objects.create()
    return render(request, 'invitation.html', {'button': button})


def game(request):
    """Представление игры"""
    number = randint(1, 100)
    return render(request, "game.html", {"number": number})