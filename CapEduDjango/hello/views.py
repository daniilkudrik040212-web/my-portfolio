from django.http import HttpResponse

def request_info_view(request):
    method = request.method
    path_str = request.path
    user_agent = request.headers.get('User-Agent','')

    text = f"метод: {method}, путь: {path_str}, браузер: {user_agent}"
    responce = HttpResponse(text, content_type="text/plain")
    responce['Secret-Code'] = '123ABC'
    return responce 

def user_profile_view(request, username):
    return HttpResponse(f"Профиль пользователя: {username}", content_type="text/plain")
