from django import forms

from .models import EnterNumber


class EnterNumberForm(forms.ModelForm):
    class Meta:
        model = EnterNumber
        fields = ['user_number']