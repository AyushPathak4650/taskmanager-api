from django.urls import path
from .views import TaskListCreateView, TaskDetailView, AdminAllTasksView

urlpatterns = [
    path('tasks/',           TaskListCreateView.as_view(), name='task-list'),
    path('tasks/<int:pk>/',  TaskDetailView.as_view(),     name='task-detail'),

    # Admin-only endpoint — returns every task in the system
    path('admin/tasks/',     AdminAllTasksView.as_view(),  name='admin-task-list'),
]
