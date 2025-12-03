from django.shortcuts import render, redirect
from django.contrib.auth import login, authenticate, logout
from django.contrib import messages
from .forms import RegisterForm
from .models import UserProfile


def index(request):
    return render(request, "main/index.html")


def login_view(request):
    if request.method == "POST":
        user = authenticate(
            username=request.POST["username"], password=request.POST["password"]
        )
        if user:
            login(request, user)
            return redirect("index")
        messages.error(request, "Неверный логин или пароль")
    return render(request, "main/login.html")


def auth_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            user.name = form.cleaned_data["name"]
            user.email = form.cleaned_data["email"]
            user.save()
            UserProfile.objects.create(
                user=user,
                phone=form.cleaned_data["phone"],
            )
            login(request, user)
            messages.success(request, "Регистрация прошла успешно!")
            return redirect("index")
    else:
        form = RegisterForm()
    return render(request, "main/auth.html", {"form": form})


def logout_view(request):
    logout(request)
    return redirect("index")
