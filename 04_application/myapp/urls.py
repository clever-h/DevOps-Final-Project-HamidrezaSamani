from django.contrib import admin
from django.urls import path
from tasks import views

urlpatterns = [
    path('admin/', admin.site.urls),
    path('health/', views.health_check, name='health_check'),
    path('api/tasks/', views.task_list, name='task_list'),
    path('api/tasks/<int:pk>/', views.task_detail, name='task_detail'),
]
