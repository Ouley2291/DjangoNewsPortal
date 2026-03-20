from django import forms
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth.models import User


class LoginForm(AuthenticationForm):
    username = forms.CharField(widget=forms.TextInput(attrs={
        "placeholder": 'username',
        "class": 'w-full rounded-xl px-6 py-4'
    }))

    password = forms.CharField(widget=forms.PasswordInput(attrs={
        "placeholder": 'password',
        "class": 'w-full rounded-xl px-6 py-4'
    }))

class SignUpForm(UserCreationForm):
    class Meta:
        model = User
        fields = ('username', 'email', 'password1', 'password2')

    username = forms.CharField(widget=forms.TextInput(attrs={
        "placeholder": 'username',
        "class": 'w-full rounded-xl px-6 py-4'
    }))

    email = forms.CharField(widget=forms.EmailInput(attrs={
        "placeholder": 'email',
        "class": 'w-full rounded-xl px-6 py-4'
    }))

    password1 = forms.CharField(widget=forms.PasswordInput(attrs={
        "placeholder": 'password',
        "class": 'w-full rounded-xl px-6 py-4'
    }))

    password2 = forms.CharField(widget=forms.PasswordInput(attrs={
        "placeholder": 'repeat password',
        "class": 'w-full rounded-xl px-6 py-4'
    }))