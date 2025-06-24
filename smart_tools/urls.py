from django.urls import path
from .views import (
    SmartDocumentScannerView,
    SmartFormFillerView,
    DocumentDataAnalyzerView,
)

urlpatterns = [
    path('document-scanner/', SmartDocumentScannerView.as_view(), name='document_scanner'),
    path('form-filler/', SmartFormFillerView.as_view(), name='form_filler'),
    path('data-analyzer/', DocumentDataAnalyzerView.as_view(), name='data_analyzer'),
]