from rest_framework import serializers

def validate_title(value):
  if len(value) < 5:
    raise serializers.ValidationError('Title must be at least 5 characters.')
  return value

def validate_description(value):
  if len(value) < 20:
    raise serializers.ValidationError('Description must be at least 20 characters.')
  return value
