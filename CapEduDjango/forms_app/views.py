from django import forms 
from django.shortcuts import render

LANGUAGE_CHOICES = [
    ('python', 'Python'),
    ('javascript', 'JavaScript'),
    ('java', 'Java'),
    ('cpp', 'C++'),
]

class UserForm(forms.Form):
    name = forms.CharField(label='Ваше имя', max_length=100)
    age = forms.IntegerField(label='Ваш возраст', min_value=100)
    languges = forms .MultipleChoiceField(
        label='Языки программирование',
        choices=LANGUAGE_CHOICES,
        widget=forms.CheckboxSelectMultiple
    )

def index(request):
    submitted_data = None 
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            submitted_data = form.cleaned_data
    else:
        form = UserForm()

    return render(request, 'forms_app/index.html', {
        'form': form,
        'submitted_data': submitted_data
    })