from django.utils import timezone
from rest_framework import serializers

def validate_project_name(value):
    if len(value) < 3:
        raise serializers.ValidationError("Name too short.")
    return value

def validate_project_deadline(value):
    if value and value < timezone.now():
        raise serializers.ValidationError("Deadline cannot be in the past.")
    return value