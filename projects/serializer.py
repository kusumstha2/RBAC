from rest_framework import serializers
from .models import Project
from common.enums.project_priority import Priority
from common.validations import validate_project_name, validate_project_deadline

class ProjectSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    title = serializers.CharField(max_length=255)
    description = serializers.CharField(required=False, allow_blank=True)
    priority = serializers.ChoiceField(choices=Priority.choices)
    deadline = serializers.DateTimeField(required=False, allow_null=True)
    created_by = serializers.PrimaryKeyRelatedField(read_only=True)
    created_at = serializers.DateTimeField(read_only=True)
    updated_at = serializers.DateTimeField(read_only=True)

    # Validation
    def validate_name(self, value):
        return validate_project_name(value)

    def validate_deadline(self, value):
        return validate_project_deadline(value)

    # Create/Update
    def create(self, validated_data):
        return Project.objects.create(**validated_data)

    def update(self, instance, validated_data):
        for field in ["name", "description", "priority", "deadline"]:
            if field in validated_data:
                setattr(instance, field, validated_data[field])
        instance.save()
        return instance