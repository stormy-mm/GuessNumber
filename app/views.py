from django.shortcuts import render, redirect

from .forms import EnterNumberForm
from .models import ButtonGame, GuessNumber


def invitation(request):
    """Представление приглашения"""
    button = ButtonGame.objects.create()
    return render(request, 'invitation.html', {'button': button})


def game(request):
    """Представление игры"""
    if request.method == "POST":
        form = EnterNumberForm(request.POST)
        if form.is_valid():
            form.save(commit=False)
            return redirect("game")
    else:
        form = EnterNumberForm()

    number = GuessNumber.objects.last()

    context = {
        "form": form,
        "number": number
    }

    return render(request, "game.html", context)

