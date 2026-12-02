from django.urls import path
from . import views

#Url documentation: https://docs.djangoproject.com/en/6.1/topics/http/urls/
urlpatterns = [path("signup/", views.signup, name="signup"), path("login/", views.user_login, name="login")]
