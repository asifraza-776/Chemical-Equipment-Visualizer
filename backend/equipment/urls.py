from django.urls import path
from .views import upload_csv, generate_pdf

urlpatterns = [
    path('upload/', upload_csv),
    path('report/', generate_pdf),
]

