import json
from http.client import responses

from django.http import HttpResponse
from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm, AuthenticationForm
from django.contrib.auth import login
from django.views.decorators.csrf import csrf_exempt

USERS = {
    1: {"username": "alice", "score": 120},
    2: {"username": "bob", "score": 80},
    3: {"username": "charlie", "score": 200},
}

def profile(request, user_id):

    user = USERS.get(user_id)
    if not user:
        return HttpResponse("Пользователь не найден")

    if request.method == "GET":
        if user["score"] >= 100:
            return HttpResponse(f"Пользователь {user["username"]} активен. Очки: {user["score"]}")
        return HttpResponse(f"Пользоватеь {user["username"]} недостатточно активен")

    return HttpResponse("Используйте GET-запрос")


# TASKS = {
#     1: {"text": "погладить котика", "done": False},
#     2: {"text": "помыть котика", "done": True},
#     3: {"text": "спрятаться от котика", "done": False},
# }
#
# def add_task(request):
#     if request.method == "POST":
#         data = json.loads(request.body)
#         new_id = max(TASKS.keys()) + 1
#         TASKS[new_id] = {"text": data["text"], "done": False}
#         return JsonResponse({"id": new_id, **TASKS[new_id]})
#     return HttpResponse("Используйте POST-запрос")



def home(request):
    return HttpResponse('Привет, Django!')

def hello_name(request, name):
    return HttpResponse(f'Привет, {name}')

@csrf_exempt
def hello_name_post(request):
    print(request)
    if request.method == 'POST':
        json_data = json.loads(request.body)
        name = json_data.get("name")
        if name:
            return HttpResponse(f'Привет, {name}')
        return HttpResponse('Имя не указано')
    return HttpResponse('Введите имя')

def register(request):
    if request.method == 'POST':
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('login')

    else:
        form = UserCreationForm()

    return render(request, 'register.html', {'form': form})

# def custom_login(request):
#     if request.method == 'POST':
#         form = AuthenticationForm(request, data=request.POST)
#         if form.is_valid():
#             user = form.get_user()
#             login(request, user)
#             return redirect('game')
#     else:
#         form = AuthenticationForm()
#
#     return render(request, 'login.html', {'form': form})

