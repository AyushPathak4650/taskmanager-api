from rest_framework import serializers
from .models import Task


class TaskSerializer(serializers.ModelSerializer):
    owner_email = serializers.ReadOnlyField(source='owner.email')

    class Meta:
        model  = Task
        fields = (
            'id', 'title', 'description',
            'status', 'priority', 'due_date',
            'owner_email', 'created_at', 'updated_at',
        )
        read_only_fields = ('id', 'owner_email', 'created_at', 'updated_at')

    def validate_title(self, value):
        value = value.strip()
        if not value:
            raise serializers.ValidationError("Title cannot be empty.")
        return value
