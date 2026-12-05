from django.shortcuts import render, redirect, get_object_or_404
from django.contrib import messages
from .models import User, Message
from .forms import UserForm, MessageForm, MessageEditForm

def register_view(request):
    if request.method == 'POST':
        form = UserForm(request.POST)
        if form.is_valid():
            user = form.save()
            request.session['user_id'] = user.id
            return redirect('chat_room')
    else:
        form = UserForm()
    return render(request, 'chat/register.html', {'form': form})

def chat_view(request):
    user_id = request.session.get('user_id')
    if not user_id:
        return redirect('register')

    current_user = User.objects.get(id=user_id)
    chat_messages = Message.objects.filter(is_archived=False).order_by('created_at')

    filter_date = request.GET.get('date')
    if filter_date:
        chat_messages = chat_messages.filter(created_at__date=filter_date)

    archived_messages = Message.objects.filter(user=current_user, is_archived=True).order_by('-created_at')

    if request.method == 'POST':
        form = MessageForm(request.POST)
        if form.is_valid():
            message = form.save(commit=False)
            message.user = current_user
            message.save()
            return redirect('chat_room')
    else:
        form = MessageForm()

    context = {
        'user': current_user,
        'messages': chat_messages,
        'archived_messages': archived_messages,
        'form': form,
        'filter_date': filter_date,
    }
    return render(request, 'chat/chat.html', context)

def edit_message(request, message_id):
    user_id = request.session.get('user_id')
    message = get_object_or_404(Message, id=message_id)

    if message.user.id != user_id:
        messages.error(request, 'Вы не можете редактировать чужое сообщение.')
        return redirect('chat_room')

    if request.method == 'POST':
        form = MessageEditForm(request.POST, instance=message)
        if form.is_valid():
            form.save()
            messages.success(request, 'Сообщение успешно отредактировано!')
            return redirect('chat_room')
    else:
        form = MessageEditForm(instance=message)

    return render(request, 'chat/edit_message.html', {'form': form, 'message': message})

def delete_message(request, message_id):
    user_id = request.session.get('user_id')
    message = get_object_or_404(Message, id=message_id)

    if message.user.id != user_id:
        messages.error(request, 'Вы не можете удалить чужое сообщение.')
        return redirect('chat_room')

    if request.method == 'POST':
        message.is_archived = True
        message.save()
        messages.success(request, 'Сообщение успешно удалено (перемещено в архив).')
        return redirect('chat_room')

    return render(request, 'chat/confirm_delete.html', {'message': message})

def restore_message(request, message_id):
    user_id = request.session.get('user_id')
    message = get_object_or_404(Message, id=message_id)

    if message.user.id == user_id:
        message.is_archived = False
        message.save()
        messages.success(request, 'Сообщение восстановлено из архива!')

    return redirect('chat_room')