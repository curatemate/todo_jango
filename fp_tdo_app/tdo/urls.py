from django.urls import path
from . import views

urlpatterns = [
    path('', views.index, name='home'),
    path('tasks/', views.list_tasks, name='list_tasks'),
    path('tasks/<int:task_id>/toggle/', views.toggle_task, name='toggle_task'),
    path('tasks/<int:task_id>/delete/', views.delete_task, name='delete_task'),
    path('login/', views.login_view, name='login'),
    path('logout/', views.logout_view, name='logout'),
    path('register/', views.register_view, name='register'),
]
 
