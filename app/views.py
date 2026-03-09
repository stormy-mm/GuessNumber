from django.shortcuts import render
from .models import ButtonGame, GuessNumber


def invitation(request):
    """Представление приглашения"""
    button = ButtonGame.objects.create()
    return render(request, 'invitation.html', {'button': button})


def game(request):
    """Представление игры"""
    number = GuessNumber.objects.create()
    return render(request, "game.html", {"number": number})