from django.shortcuts import render, redirect
from django.contrib.auth import authenticate, login, logout
from django.contrib.auth.models import User
from django.shortcuts import render, redirect, get_object_or_404
from django.contrib.auth.decorators import login_required
from .models import Task
from django.utils import timezone


def Home(request):
    return render(request, "Home.html")

def Signup(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = User.objects.create_user(username=username, password=password)
        user.save()
        return redirect("login")  # 👈 goes to login after signup
    return render(request, "Signup.html")

def Login(request):
    if request.method == "POST":
        username = request.POST["username"]
        password = request.POST["password"]
        user = authenticate(request, username=username, password=password)
        if user is not None:
            login(request, user)
            return redirect("home")  # 👈 goes to home after login
    return render(request, "Login.html")

def Logout(request):
    logout(request)
    return redirect("login")

def Contact(request):
    return render(request, "Contact.html")

@login_required(login_url="/login/")
def task_list(request):
    tasks = Task.objects.filter(user=request.user)  # only show logged-in user's tasks
    completed_count = tasks.filter(completed=True).count()
    pending_count = tasks.filter(completed=False).count()
    return render(request, "task_list.html", {
        "tasks": tasks,
        "completed_count": completed_count,
        "pending_count": pending_count
    })

@login_required
def add_task(request):
    if request.method == "POST":
        title = request.POST.get("title")
        description = request.POST.get("description")
        Task.objects.create(user=request.user, title=title, description=description)
        return redirect("task_list")
    return render(request, "add_task.html")

@login_required
def complete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.completed = True
    task.completed_at = timezone.now()
    task.save()
    return redirect("task_list")

@login_required
def delete_task(request, task_id):
    task = get_object_or_404(Task, id=task_id, user=request.user)
    task.delete()
    return redirect("task_list")