from django.shortcuts import render

from .exceptions import GameOver

from .forms import EnterNumberForm
from .models import ButtonGame, Game


YOU_WIN = "You win!"
YOU_LOSE = "You lose!"
YOU_DID_NOT_GUESS = "You didn't guess the number."
YOUR_NUM_IS_LESS = "Your number is less"
YOUR_NUM_IS_MORE = "Your number is more"


def invitation(request):
    """Представление приглашения"""
    button = ButtonGame.objects.create()
    return render(request, 'invitation.html', {'button': button})


def game(request):
    """Представление игры"""
    if request.method == "POST":
        form = EnterNumberForm(request.POST)
        if form.is_valid():
            guess = form.cleaned_data['user_number'] # получение пользовательского числа
            game_ = Game.objects.last() # получение последней игры

            if game_.check_guess(guess):
                message = YOU_WIN
                form = False
            else:
                try:
                    game_.reduce_attempt()
                    message = YOU_DID_NOT_GUESS
                    message += '\n\n' + (YOUR_NUM_IS_MORE if game_.check_volume(guess) else YOUR_NUM_IS_LESS)
                except GameOver:
                    message = YOU_LOSE
                    form = False

            return render(request, "game.html", {
                "form": form,
                "message": message,
                "game": game_,
            })

    return render(request, "game.html", {
        "form": EnterNumberForm(),
        "game": Game.objects.create(),
    })