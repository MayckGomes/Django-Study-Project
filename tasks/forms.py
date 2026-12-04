from django import forms
from .models import TasksModel

class InitialTaskForm(forms.ModelForm):
    class Meta:
        model = TasksModel
        fields = ['title', 'body']


class TaskForm(forms.ModelForm):
    class Meta:
        model = TasksModel
        fields = ['title', 'body', 'finished']