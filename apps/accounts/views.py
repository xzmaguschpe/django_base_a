from django.shortcuts import render, redirect
from django.contrib.auth.forms import UserCreationForm
from django.contrib.auth.views import LoginView
from django.contrib.auth.views import LogoutView

class UserLogoutView(LogoutView):
    next_page = "login"

class UserLoginView(LoginView):
    template_name = "accounts/login.html"



def register(request):
    if request.method == "POST":
        form = UserCreationForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect("register")
    else:
        form = UserCreationForm()

    return render(request, "accounts/register.html", {"form": form})


