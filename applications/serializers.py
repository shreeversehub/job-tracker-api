from django.utils import timezone
from rest_framework import serializers

from .models import Application


class ApplicationSerializer(serializers.ModelSerializer):
    class Meta:
        model = Application
        fields = ["id", "company", "role", "status", "applied_on", "notes", "created_at"]
        read_only_fields = ["id", "created_at"]

    def validate_applied_on(self, value):
        if value > timezone.localdate():
            raise serializers.ValidationError("Date cannot be in the future.")
        return value
