from unittest import TestCase

from app.forms import EnterNumberForm


class EnterNumberFormTest(TestCase):
    """Тест формы ввода числа"""

    def test_form_accepts_valid_number(self):
        """Тест: форма принимает валидное число"""
        form = EnterNumberForm(data={"user_number": 42})
        self.assertTrue(form.is_valid())

    def test_form_rejects_invalid_number(self):
        """Тест: форма не принимает невалидное число"""
        form = EnterNumberForm(data={"user_number": 200})
        self.assertFalse(form.is_valid())