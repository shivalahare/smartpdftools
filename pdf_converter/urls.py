from django.urls import path
from .views import (
    ExcelToPDFView, WordToPDFView, PDFToImageView,
    ExcelPDFDownloadView, WordPDFDownloadView, PDFImageDownloadView
)

urlpatterns = [
    path('excel-to-pdf/', ExcelToPDFView.as_view(), name='excel_to_pdf'),
    path('excel-to-pdf/download/<uuid:file_id>/', ExcelPDFDownloadView.as_view(), name='excel_pdf_download'),

    path('word-to-pdf/', WordToPDFView.as_view(), name='word_to_pdf'),
    path('word-to-pdf/download/<uuid:file_id>/', WordPDFDownloadView.as_view(), name='word_pdf_download'),

    path('pdf-to-image/', PDFToImageView.as_view(), name='pdf_to_image'),
    path('pdf-to-image/download/<uuid:file_id>/<int:page>/', PDFImageDownloadView.as_view(), name='pdf_image_download'),
]