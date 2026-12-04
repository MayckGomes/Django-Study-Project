from django.db import models

# Create your models here.
class TasksModel(models.Model):
    title = models.CharField(max_length=200)
    body = models.TextField()
    finished = models.BooleanField(default=False)
    created_date = models.DateTimeField(auto_now_add=True)