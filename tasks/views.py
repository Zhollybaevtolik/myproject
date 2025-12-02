from django.shortcuts import render, get_object_or_404, redirect
from django.contrib.auth.decorators import login_required
from .models import Task
from .forms import TaskForm, RegisterForm
from django.contrib import messages
from django.db.models import Q
from django.contrib.auth import login

def register_view(request):
    if request.method == "POST":
        form = RegisterForm(request.POST)
        if form.is_valid():
            user = form.save()
            login(request, user)
            messages.success(request, "Регистрация успешна.")
            return redirect("tasks:index")
    else:
        form = RegisterForm()
    return render(request, "tasks/register.html", {"form": form})


@login_required
def index(request):
    q = request.GET.get("q", "")
    tasks = Task.objects.filter(owner=request.user)
    if q:
        tasks = tasks.filter(
            Q(title__icontains=q) | Q(description__icontains=q)
        )
    return render(request, "tasks/index.html", {"tasks": tasks, "q": q})


@login_required
def task_create(request):
    if request.method == "POST":
        form = TaskForm(request.POST)
        if form.is_valid():
            task = form.save(commit=False)
            task.owner = request.user
            task.save()
            messages.success(request, "Задача создана.")
            return redirect("tasks:index")
    else:
        form = TaskForm()
    return render(request, "tasks/task_form.html", {"form": form, "title": "Создать задачу"})


@login_required
def task_edit(request, pk):
    task = get_object_or_404(Task, pk=pk, owner=request.user)
    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            messages.success(request, "Задача обновлена.")
            return redirect("tasks:index")
    else:
        form = TaskForm(instance=task)
    return render(request, "tasks/task_form.html", {"form": form, "title": "Редактировать задачу"})


@login_required
def task_delete(request, pk):
    task = get_object_or_404(Task, pk=pk, owner=request.user)
    if request.method == "POST":
        task.delete()
        messages.success(request, "Задача удалена.")
        return redirect("tasks:index")
    return render(request, "tasks/task_confirm_delete.html", {"task": task})


@login_required
def task_detail(request, pk):
    task = get_object_or_404(Task, pk=pk, owner=request.user)
    return render(request, "tasks/detail.html", {"task": task})


@login_required
def task_toggle(request, pk):
    task = get_object_or_404(Task, pk=pk, owner=request.user)
    if request.method == "POST":
        task.completed = not task.completed
        task.save()
        return redirect("tasks:index")
    return redirect("tasks:index")
