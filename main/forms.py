from django import forms
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.password_validation import validate_password
from django.core.exceptions import ValidationError
from django.contrib.auth.models import User
import re


class RegisterForm(UserCreationForm):
    username = forms.CharField(
        widget=forms.TextInput(attrs={"placeholder": "Логин"}),
        help_text="Латиница и цифры, не менее 6 символов",
        min_length=6,
    )

    name = forms.CharField(
        widget=forms.TextInput(attrs={"placeholder": "ФИО"}),
        help_text="Только кириллица",
    )
    email = forms.EmailField(
        widget=forms.EmailInput(attrs={"placeholder": "Почта"}),
        help_text="example@mail.ru",
    )
    phone = forms.CharField(
        widget=forms.TextInput(attrs={"placeholder": "Номер телефона"}),
        help_text="Формат: 8(XXX)XXX-XX-XX",
    )
    password1 = forms.CharField(
        label="Пароль",
        widget=forms.PasswordInput(attrs={"placeholder": "Пароль"}),
        help_text="Минимум 8 символов",
        validators=[validate_password],
    )
    password2 = forms.CharField(
        label="Пароль",
        widget=forms.PasswordInput(attrs={"placeholder": "Повторите пароль"}),
        help_text="Минимум 8 символов",
        validators=[validate_password],
    )

    class Meta:
        model = User
        fields = [
            "username",
            "name",
            "email",
            "phone",
            "password1",
            "password2",
        ]

    def __init__(self, *args, **kwargs):
        super().__init__(*args, **kwargs)

    def clean_username(self):
        username = self.cleaned_data.get("username")
        if not re.match(r"^[a-zA-Z0-9]+$", username):
            raise forms.ValidationError(
                "Логин должен содержать только латинские буквы и цифры"
            )
        return username

    def clean_name(self):
        name = self.cleaned_data.get("name")
        if not re.match(r"^[а-яА-ЯёЁ\s]+$", name):
            raise forms.ValidationError(
                "ФИО должно содержать только кириллические буквы"
            )
        return name

    def clean_phone(self):
        phone = self.cleaned_data.get("phone", "")

        phone_digits = re.sub(r"\D", "", phone)

        if len(phone_digits) != 11:
            raise ValidationError("Номер должен содержать 11 цифр")

        if not phone_digits.startswith(("8")):
            raise ValidationError("Номер должен начинаться с 8")

        formatted_phone = "8" + phone_digits[1:]

        return formatted_phone
