from django.shortcuts import render, redirect

from .forms import EnterNumberForm
from .models import ButtonGame, GuessNumber


def invitation(request):
    """Представление приглашения"""
    button = ButtonGame.objects.create()
    return render(request, 'invitation.html', {'button': button})

def enter_number(request):
    """Представление ввода числа"""
    if request.method == "POST":
        form = EnterNumberForm(data=request.POST)
    else:
        form = EnterNumberForm()

    return form

def game(request):
    """Представление игры"""
    form = enter_number(request)
    number = GuessNumber.objects.create()
    context = {"number": number, "form": form}
    return render(request, "game.html", context)

