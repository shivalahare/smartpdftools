from django.urls import path
from .views import (
    PDFMergerView, PDFMergerDownloadView,
    PDFSplitterView, PDFSplitterDownloadView
)

urlpatterns = [
    path('merge/', PDFMergerView.as_view(), name='pdf_merger'),
    path('merge/download/', PDFMergerDownloadView.as_view(), name='pdf_merger_download'),
    path('split/', PDFSplitterView.as_view(), name='pdf_splitter'),
    path('split/download/<int:idx>/', PDFSplitterDownloadView.as_view(), name='pdf_splitter_download'),
]