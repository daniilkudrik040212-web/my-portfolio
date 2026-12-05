from django import forms

class UserForm(forms.Form):
    name = forms.CharField(max_length=100, required=True)
    email = forms.EmailField(required=False, label="электронная почта")
    password = forms.CharField(
        widget=forms.PasswordInput,
        min_length=8,
        required=True,
        label="пароль"
    )