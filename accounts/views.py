from django.shortcuts import render, redirect
from django.contrib.auth.models import User
from django.contrib.auth import authenticate, login
import re


#User documentation https://docs.djangoproject.com/en/6.1/ref/contrib/auth/
def signup(request):

  if request.method == "POST":
    username = request.POST.get("username", "").strip()
    password = request.POST.get("password", "")
    verifyPassword = request.POST.get("verifyPassword", "")
    email = request.POST.get("email", "").strip()

    usernameM = ""
    passwordM = ""
    emailM = ""

    #Check if username is valid
    if User.objects.filter(username_iexact=username).exists():
      usernameM = "This username is taken"
    elif not username:
      usernameM = "Please insert a username"
    else:
      usernameM = "Valid Username"

    #Check if passwords match
    if password != verifyPassword:
      passwordM = "Password Does Not Match"
    elif not password:
      passwordM = "Password is required"
    else:
      passwordM = "Passwords Match"

    if User.objects.filter(email_iexact = email).exists():
      emailM = "There is already an account associated with this email"
    elif not re.match(r"^[\w.+-]+@[\w-]+\.[\w.-]+$", email):
      emailM = "Please insert a valid email address"
    else:
      emailM = "Valid Email"

    if usernameM == "Valid Username" and passwordM == "Passwords Match" and emailM == "Valid Email":
      user = User.objects.create_user(username = username, password = password, email = email)
      login(request, user)
      return render(request, "signup.html", {"usernameM": usernameM, "passwordM": passwordM, "emailM": emailM})
  return render(request, "signup.html")

def user_login(request):
  if request.method =="POST":
    username = request.POST.get("username", "").strip()
    password = request.POST.get("paswword","")
    user = authenticate(request, username = username, password = password)
    if user is not None:
      login(request, user)
      return redirect("home")
    else:
      return render(request, "login.html", {"errorM": "Incorrect username or password"})
  return render(request, "login.html")
# Create your views here.
