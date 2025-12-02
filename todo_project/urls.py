from django.contrib import admin
from django.urls import path, include
from django.contrib.auth import views as auth_views
from tasks import views as task_views

urlpatterns = [
    # ... ваши существующие маршруты ...
    path('accounts/', include('django.contrib.auth.urls')),  # добавьте это
]

urlpatterns = [
    path('admin/', admin.site.urls),
    path('register/', task_views.register_view, name='register'),
    path('login/', auth_views.LoginView.as_view(template_name='tasks/login.html'), name='login'),
    path('logout/', auth_views.LogoutView.as_view(), name='logout'),
    path('', include(('tasks.urls', 'tasks'), namespace='tasks')),
]
path('login/', auth_views.LoginView.as_view(template_name='tasks/login.html'), name='login'),
path('accounts/', include('django.contrib.auth.urls')),
