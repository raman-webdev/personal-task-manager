from django.shortcuts import render
from api.models import Task
from api.serializers import TaskSerializer
from rest_framework import generics, permissions
from api.permissions import IsAdminOrOwner
  
# Create your views here.

class TaskListCreateAPIView(generics.ListCreateAPIView):
  queryset = Task.objects.all()
  serializer_class = TaskSerializer
  permission_classes = [permissions.IsAuthenticatedOrReadOnly]
  
  def perform_create(self, serializer):
    return serializer.save(created_by=self.request.user)
  
  
class TaskDetailAPIView(generics.RetrieveUpdateDestroyAPIView):
  queryset = Task.objects.all()
  serializer_class = TaskSerializer
  lookup_field = 'id'
  permission_classes = [IsAdminOrOwner]
