from .models import Report
from .tasks import generate_report

class ReportService:

    @staticmethod
    def create_report(user, validated_data):
        report = Report.objects.create(user=user,title=validated_data["title"])
        generate_report.delay(report.id)
        return report
 
 
    @staticmethod
    def get_reports(user):
        return Report.objects.filter(user=user).order_by("-created_at")


    @staticmethod
    def get_report(user, report_id):
        return Report.objects.get(id=report_id,user=user)

 