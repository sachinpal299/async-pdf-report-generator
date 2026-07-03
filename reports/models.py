from django.conf import settings
from django.db import models


class Report(models.Model):

    class Status(models.TextChoices):
        PENDING = "PENDING", "Pending"
        PROCESSING = "PROCESSING", "Processing"
        COMPLETED = "COMPLETED", "Completed"
        FAILED = "FAILED", "Failed"

    user = models.ForeignKey(settings.AUTH_USER_MODEL,on_delete=models.CASCADE,related_name="reports")
    title = models.CharField(max_length=255)
    status = models.CharField(max_length=20,choices=Status.choices,default=Status.PENDING)
    pdf_file = models.FileField(upload_to="reports/",blank=True,null=True)
    error_message = models.TextField(blank=True,null=True)
    created_at = models.DateTimeField(auto_now_add=True)
    completed_at = models.DateTimeField(blank=True,null=True )

    def __str__(self):
        return f"{self.title} - {self.status}"





