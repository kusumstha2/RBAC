from rest_framework import serializers
from dailylog.models import DailyLog

class DailyLogSerializer(serializers.Serializer):
    id = serializers.IntegerField(read_only=True)
    user = serializers.IntegerField(read_only=True)
    task = serializers.IntegerField()
    description = serializers.CharField()
    date = serializers.DateField(read_only=True)
    notes = serializers.CharField(required=False, allow_blank=True)

    # Validation for meaningful description
    def validate_description(self, value):
        if len(value.strip()) < 5:
            raise serializers.ValidationError("Description too short, be more detailed.")
        return value

    # Create method
    def create(self, validated_data):
        user = self.context['request'].user
        return DailyLog.objects.create(user=user, **validated_data)

    # Update method
    def update(self, instance, validated_data):
        instance.description = validated_data.get('description', instance.description)
        instance.notes = validated_data.get('notes', getattr(instance, 'notes', ''))
        instance.save()
        return instance