import os

from django.conf import settings

from reportlab.lib.units import inch

from reportlab.pdfgen import canvas


class PDFService:

    @staticmethod
    def generate(report, data):

        folder = os.path.join(settings.MEDIA_ROOT,"reports")

        os.makedirs(folder, exist_ok=True)

        filename = f"report_{report.id}.pdf"

        filepath = os.path.join(folder,filename)

        pdf = canvas.Canvas(filepath)

        pdf.setFont("Helvetica-Bold",18)

        pdf.drawString(180,800,"Sales Report🚨")

        pdf.setFont("Helvetica",12)

        y = 760

        pdf.drawString(50,y,f"Title : {report.title}")

        y -= 30

        pdf.drawString(50,y,f"Orders : {data['orders']}")

        y -= 25

        pdf.drawString(50,y,f"Customers : {data['customers']}")

        y -= 25

        pdf.drawString(50,y,f"Payments : {data['payments']}")

        y -= 25

        pdf.drawString(50,y,f"Inventory : {data['inventory']}")

        pdf.save()

        return f"reports/{filename}"