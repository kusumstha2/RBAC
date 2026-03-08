from rest_framework import serializers
from django.contrib.auth import get_user_model
from common.services.user_services import create_user
from common.services.email_services import send_welcome_email

User = get_user_model()

class UserCreateSerializer(serializers.ModelSerializer):
    password = serializers.CharField(write_only=True, min_length=6)

    class Meta:
        model = User
        fields = ["id", "email", "password", "role", "phone_number", "is_active"]
        read_only_fields = ["id"]

    def create(self, validated_data):
        user = create_user(validated_data)
        send_welcome_email(user)
        return user