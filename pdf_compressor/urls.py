from django.urls import path
from .views import (
    PDFCompressorView, PDFCompressorDownloadView
)

urlpatterns = [
    path('compress-pdf/', PDFCompressorView.as_view(), name='pdf_compressor'),
    path('compress-pdf/download/', PDFCompressorDownloadView.as_view(), name='pdf_compressor_download'),
]