from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.contrib import messages
from django.contrib.auth.decorators import login_required

from .models import Task


@login_required(login_url='login')
def list_tasks(request):
    if request.method == "POST":
        # Add a new task
        title = request.POST.get("title")
        if title:
            Task.objects.create(title=title, completed=False)
        return redirect("list_tasks")

    tasks = Task.objects.all()
    return render(request, "tdo/list_tasks.html", {"tasks": tasks})


def toggle_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.completed = not task.completed
    task.save()
    return redirect("list_tasks")


def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id)
    task.delete()
    return redirect("list_tasks")


def index(request):
    return render(request, 'tdo/home.html')


def login_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        password = request.POST.get("password")

        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("list_tasks")
        else:
            messages.error(request, "Invalid username or password.")

    return render(request, "tdo/login.html")


def logout_view(request):
    logout(request)
    return redirect("login")  # Better to go back to login


def register_view(request):
    if request.method == "POST":
        username = request.POST.get("username")
        email = request.POST.get("email")
        password = request.POST.get("password")

        if User.objects.filter(username=username).exists():
            messages.error(request, "Username already exists.")
        else:
            user = User.objects.create_user(username=username, email=email, password=password)
            login(request, user)  # auto login after register
            return redirect("list_tasks")

    return render(request, "tdo/register.html")
