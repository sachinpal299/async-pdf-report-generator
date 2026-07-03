from rest_framework import serializers
from .models import Report


class CreateReportSerializer(serializers.ModelSerializer):

    class Meta:
        model = Report
        fields = [
            "title"
        ]


class ReportSerializer(serializers.ModelSerializer):

    class Meta:
        model = Report
        fields = "__all__"
        read_only_fields = (
            "id",
            "user",
            "status",
            "pdf_file",
            "error_message",
            "created_at",
            "completed_at",
        )