from django.contrib import admin 
from django.urls import path
from .views import request_info_view, user_profile_view

urlpatterns = [
    path('admin/',admin.site.urls),
    path('info/', request_info_view),
    path('user/<str:username>/', user_profile_view),
]