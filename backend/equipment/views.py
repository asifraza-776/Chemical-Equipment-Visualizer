import pandas as pd
import io
import matplotlib.pyplot as plt
from reportlab.lib.utils import ImageReader

from django.http import FileResponse
from rest_framework.decorators import api_view
from rest_framework.response import Response

from reportlab.lib.pagesizes import A4
from reportlab.pdfgen import canvas

from .models import UploadHistory


# ================= CSV UPLOAD + ANALYSIS =================
@api_view(['POST'])
def upload_csv(request):
    if 'file' not in request.FILES:
        return Response({"error": "No file uploaded"}, status=400)

    file = request.FILES['file']
    df = pd.read_csv(file)

    data = {
        "total_equipment": len(df),
        "avg_temperature": round(df['Temperature'].mean(), 2),
        "avg_pressure": round(df['Pressure'].mean(), 2),
        "avg_flowrate": round(df['Flowrate'].mean(), 2),
        "type_distribution": df['Type'].value_counts().to_dict()
    }

    UploadHistory.objects.create(
        total_equipment=data["total_equipment"],
        avg_temperature=data["avg_temperature"],
        avg_pressure=data["avg_pressure"],
        avg_flowrate=data["avg_flowrate"]
    )

    # keep only last 5 uploads
    extra = UploadHistory.objects.count() - 5
    if extra > 0:
        ids = UploadHistory.objects.order_by('uploaded_at').values_list('id', flat=True)[:extra]
        UploadHistory.objects.filter(id__in=list(ids)).delete()

    return Response(data)


# ================= PDF REPORT =================
@api_view(['POST'])
def generate_pdf(request):
    if 'file' not in request.FILES:
        return Response({"error": "No file uploaded"}, status=400)

    file = request.FILES['file']
    df = pd.read_csv(file)

    total = len(df)
    avg_temp = round(df['Temperature'].mean(), 2)
    avg_pressure = round(df['Pressure'].mean(), 2)

    type_dist = df['Type'].value_counts()

    img = io.BytesIO()
    plt.bar(type_dist.index, type_dist.values)
    plt.title("Equipment Type Distribution")
    plt.savefig(img, format="png")
    plt.close()
    img.seek(0)

    buffer = io.BytesIO()
    pdf = canvas.Canvas(buffer, pagesize=A4)

    pdf.drawString(50, 800, "Chemical Equipment Analysis Report")
    pdf.drawString(50, 770, f"Total Equipment: {total}")
    pdf.drawString(50, 750, f"Average Temperature: {avg_temp}")
    pdf.drawString(50, 730, f"Average Pressure: {avg_pressure}")

    pdf.drawImage(ImageReader(img), 50, 400, width=400, height=300)
    pdf.showPage()
    pdf.save()

    buffer.seek(0)
    return FileResponse(buffer, as_attachment=True, filename="report.pdf")

