from celery import shared_task
from django.utils import timezone
from .models import Report
from .pdf_service import PDFService
import traceback
from .email_service import EmailService

@shared_task
def generate_report(report_id):
    try:
        print("=" * 50)
        print("TASK STARTED")

        report = Report.objects.get(id=report_id)
        print("REPORT FOUND")

        report.status = Report.Status.PROCESSING
        report.save()

        data = {
            "orders": 120,
            "customers": 85,
            "payments": 55000,
            "inventory": 250,
        }

        print("GENERATING PDF...")

        pdf_path = PDFService.generate(report, data)

        print("PDF CREATED:", pdf_path)

        report.pdf_file = pdf_path
        report.status = Report.Status.COMPLETED
        report.completed_at = timezone.now()
        report.save()
        EmailService.send_report(report)
        print("REPORT UPDATED")
        print("=" * 50)

    except Exception:
        print("TASK FAILED")
        traceback.print_exc()

        report.status = Report.Status.FAILED
        report.error_message = traceback.format_exc()
        report.save()