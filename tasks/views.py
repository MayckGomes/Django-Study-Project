from django.shortcuts import render, redirect, get_object_or_404
from django.http import HttpResponse, HttpRequest
from .forms import InitialTaskForm, TaskForm
from .models import TasksModel

# Create your views here.

def home_task_view(request):
    context = {"tasks":TasksModel.objects.all()}

    return render(request, 'homeTask.html', context=context)

def create_task_view(request: HttpRequest):

    if request.method == "POST":
        form = InitialTaskForm(request.POST)
        if form.is_valid():
            form.save()
            return redirect('/tasks/')
            

    context = {
        "form": InitialTaskForm
    }

    return render(request,'createTask.html', context= context)

def edit_task_view(request: HttpRequest, id: int):
    task = get_object_or_404(TasksModel, pk=id)

    if request.method == "POST":
        form = TaskForm(request.POST, instance=task)
        if form.is_valid():
            form.save()
            return redirect('/tasks/')

    context = {
        "form": TaskForm(instance=task)
    }

    return render(request, 'editTask.html', context= context)


def delete_task_view(request: HttpRequest, id: int):

    task = get_object_or_404(TasksModel, pk=id)

    if request.method == "DELETE":
        task.delete()
        return redirect('/tasks/')

    context = {
        "task": task
    }

    return render(request, 'deleteTask.html', context= context)

