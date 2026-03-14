from django.shortcuts import render

from .exceptions import GameOver

from .forms import EnterNumberForm
from .models import ButtonGame, Game

YOU_WIN = "You win!"
YOU_LOSE = "You lose!"
YOU_DID_NOT_GUESS = "You didn't guess the number."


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
                message = YOU_WIN
            else:
                try:
                    game_.reduce_attempt()
                    message = YOU_DID_NOT_GUESS
                except GameOver:
                    message = YOU_LOSE

            return render(request, "game.html", {
                "form": form,
                "message": message,
                "game": game_,
            })
    else:
        form = EnterNumberForm()

    return render(request, "game.html", {
        "form": form,
        "game": Game.objects.create()
    })

