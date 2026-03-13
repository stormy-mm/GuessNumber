from django.shortcuts import render, redirect

from .forms import EnterNumberForm
from .models import ButtonGame, Game


def invitation(request):
    """Представление приглашения"""
    button = ButtonGame.objects.create()
    return render(request, 'invitation.html', {'button': button})


def game(request):
    """Представление игры"""
    if request.method == "POST":
        form = EnterNumberForm(request.POST)
        if form.is_valid():
            guess = form.cleaned_data['user_number']
            game_ = Game.objects.last()
            if game_.check_guess(guess):
                message = "You win!"
            else:
                game_.reduce_attempt()
                message = "You didn't guess the number."

            return render(request, "game.html", {
                "form": form,
                "message": message,
                "game": game_
            })
    else:
        form = EnterNumberForm()

    return render(request, "game.html", {
        "form": form,
        "game": Game.objects.last()
    })

