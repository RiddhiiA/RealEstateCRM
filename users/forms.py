from django import forms
from .models import User


class EditProfileForm(forms.ModelForm):

    class Meta:
        model = User

        fields = [
            'username',
            'email'
        ]

class SignupForm(forms.ModelForm):

    password = forms.CharField(
        widget=forms.PasswordInput
    )

    class Meta:

        model = User

        fields = [
            'username',
            'email',
            'password',
            'role'
        ]