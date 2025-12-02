from django.urls import path
from . import views

app_name = "tasks"

urlpatterns = [
    path('', views.index, name='index'),
    path('task/add/', views.task_create, name='task_add'),
    path('task/<int:pk>/', views.task_detail, name='task_detail'),
    path('task/<int:pk>/edit/', views.task_edit, name='task_edit'),
    path('task/<int:pk>/delete/', views.task_delete, name='task_delete'),
    path('task/<int:pk>/toggle/', views.task_toggle, name='task_toggle'),
]
