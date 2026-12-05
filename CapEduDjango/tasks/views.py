from django.shortcuts import render
from .forms import UserForm

def register_view(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            name = form.cleaned_data.get('name')
            email = form.cleaned_data.get('email')
            password = form.cleaned_data.get('password')

            print("полученные данные:", name, email, password)

            context = {
                'name': name,
                'email': email,
                'password': password,
            }
            return render(request,'tasks/success.html' , context)
    else:
        form = UserForm()

    return render(request, 'tasks/register.html', {'form': form})