from django.urls import path 
from . import views 

urlpatterns = [
    path('register/', views.register_view, name='register'),
    path('', views.chat_view, name='chat_room'),
    path('edit/<int:message_id>/', views.edit_message, name='edit_message'),
    path('delete/<int:message_id>/', views.delete_message, name='delete_message'),
    path('restore/<int:message_id>/', views.restore_message, name='restore_message'),
]