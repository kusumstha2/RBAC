from django.contrib.auth import get_user_model
from rest_framework import serializers

User = get_user_model()

def validate_unique_email(value):
    """Check if a user with this email already exists."""
    if User.objects.filter(email=value).exists():
        raise serializers.ValidationError("User with this email already exists.")
    return value