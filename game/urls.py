from django.urls import path
from django.contrib.auth import views as auth_views

from game.views import register, home, hello_name, hello_name_post, profile

urlpatterns = [
    path("", home),
    path('hello/<str:name>', hello_name, name='hello'),
    path('greate/', hello_name_post, name='greate'),
    path('login/', auth_views.LoginView.as_view(), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('register/', register, name='register'),
    path('profile/<int:user_id>', profile, name="profile")
]



