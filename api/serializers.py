from rest_framework import serializers
from api.models import Task
from api.validators import validate_title, validate_description


class TaskSerializer(serializers.ModelSerializer):
  title = serializers.CharField(validators=[validate_title])
  description = serializers.CharField(validators=[validate_description])
  created_by = serializers.StringRelatedField(read_only=True)
  
  class Meta:
    model = Task
    fields = '__all__'
    read_only_field = ['created_by', 'created_at']
    
    