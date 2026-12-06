from django.shortcuts import render, redirect
from django.contrib.auth.models import User, Group
from django.contrib.auth import authenticate, login
from django.contrib.auth.decorators import login_required, user_passes_test
import re


#User documentation https://docs.djangoproject.com/en/6.1/ref/contrib/auth/
def signup(request):
  #Setup variables for error/ validating messages user will recieve
  usernameM = ""
  passwordM = ""
  emailM = ""

  #Retrieve information from user input in signup file
  if request.method == "POST":                                              
    username = request.POST.get("username", "").strip()
    password = request.POST.get("password", "")
    verifyPassword = request.POST.get("verifyPassword", "")
    email = request.POST.get("email", "").strip()

    #Check if username is valid and assign corresponding message
    if User.objects.filter(username__iexact=username).exists():
      usernameM = "This username is taken"
    elif not username:
      usernameM = "Please insert a username"
    else:
      usernameM = "Valid Username"

    #Check if passwords match and assign corresponding message
    if password != verifyPassword:
      passwordM = "Password Does Not Match"
    elif not password:
      passwordM = "Password is required"
    else:
      passwordM = "Passwords Match"

      #Check if email is valid and not used and assigns corresponding message
    if User.objects.filter(email__iexact = email).exists():
      emailM = "There is already an account associated with this email"
    elif not re.match(r"^[\w.+-]+@[\w-]+\.[\w.-]+$", email):
      emailM = "Please insert a valid email address"
    else:
      emailM = "Valid Email"

    #If username, password, and emails are valid, allow user to sign in and login, otherwise realod signup page with error messages
    if usernameM == "Valid Username" and passwordM == "Passwords Match" and emailM == "Valid Email":
      user = User.objects.create_user(username = username, password = password, email = email)
      regular_users, created = Group.objects.get_or_create(name="RegularUser")
      user.groups.add(regular_users)
      login(request, user)
      return redirect("reports:report_list")
  return render(request, "accounts/signup.html", {"usernameM":usernameM, "passwordM":passwordM, "emailM":emailM})

#User login function
def user_login(request):
   #Retrieve credentials user input
  if request.method =="POST":
    username = request.POST.get("username", "").strip()
    password = request.POST.get("password","")
    user = authenticate(request, username = username, password = password)  #Check if login credentials are correct
    #Sign user in if credentials are correct, otherwise reload the page with error message
    if user is not None:
      login(request, user)  
      return redirect("reports:report_list")
    else:
      return render(request, "accounts/login.html", {"errorM": "Incorrect username or password"})
  return render(request, "accounts/login.html")

#Check if user is an admin
def is_admin(user):
  return user.groups.filter(name="Admin").exists()

#login required to view reports page
@login_required
def submit_report(request):
  return render(request, "submit_report.html")

#Login and admin status required to view report list
@login_required
def report_list(request):
  # Admin-only functionality
  return render(request, "report_list.html")
