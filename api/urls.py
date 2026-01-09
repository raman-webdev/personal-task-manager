from django.urls import path, include
from api.views import TaskListCreateAPIView, TaskDetailAPIView

urlpatterns = [
    path('tasks/', TaskListCreateAPIView.as_view(), name='task_create_list'),
    path('tasks/<int:id>/', TaskDetailAPIView.as_view(), name='task_detail'),
    path('auth/', include('rest_framework.urls')),
]