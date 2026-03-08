from rest_framework import serializers
from tasks.models import Task
from common.validations.task_validations import (
    validate_due_date,
    validate_status,
    manager_can_update_task,
)
from projects.models import Project
from  userauth.models.abstractuser import User

class TaskSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    title = serializers.CharField(max_length=255)
    project = serializers.PrimaryKeyRelatedField(queryset=Project.objects.all())
    assigned_to = serializers.PrimaryKeyRelatedField(queryset=User.objects.all())
    status = serializers.CharField(default='TODO')
    due_date = serializers.DateField(required=False)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)

    # Field-level validations
    def validate_due_date(self, value):
        return validate_due_date(value)

    def validate_status(self, value):
        instance = getattr(self, 'instance', None)
        return validate_status(instance, value)

    # Create method
    def create(self, validated_data):
        return Task.objects.create(**validated_data)

    # Update method
    def update(self, instance, validated_data):
        user = self.context['request'].user

        # Manager-level object check
        manager_can_update_task(user, instance)

        # Only update allowed fields
        for field in ['title', 'status', 'due_date']:
            if field in validated_data:
                setattr(instance, field, validated_data[field])

        instance.save()
        return instance