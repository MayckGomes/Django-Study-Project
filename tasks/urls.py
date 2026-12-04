from django.urls import path
from . import views 

urlpatterns = [
    path('', views.home_task_view),
    path('create/', views.create_task_view),
    path('edit/<int:id>', views.edit_task_view),
    path('delete/<int:id>', views.delete_task_view)
]