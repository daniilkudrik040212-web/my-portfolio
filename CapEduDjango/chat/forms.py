from django import forms
from .models import User, Message

class UserForm(forms.ModelForm):
    class Meta:
        model = User
        fields = ['name']

class MessageForm(forms.ModelForm):
    class Meta:
        model = Message 
        fields = ['text']

class MessageEditForm(forms.ModelForm):
    class Meta:
        model = Message 
        fields = ['text']
