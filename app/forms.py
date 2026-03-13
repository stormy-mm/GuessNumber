from django import forms


class EnterNumberForm(forms.Form):
    """Форма ввода числа"""

    user_number = forms.IntegerField(
        min_value=1,
        max_value=100,
        label="Enter a number"
    )