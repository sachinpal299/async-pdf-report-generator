from django.conf import settings
from django.core.mail import EmailMessage


class EmailService:

    @staticmethod
    def send_report(report):

        email = EmailMessage(
            subject="Your PDF Report",
            body="Your report has been generated successfully.✅️",
            from_email=settings.DEFAULT_FROM_EMAIL,
            to=[report.user.email],
        )

        if report.pdf_file:
            email.attach_file(report.pdf_file.path)

        email.send()