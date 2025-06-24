from django.urls import path
from .views import (
    PDFMergerView, PDFMergerDownloadView,
    PDFSplitterView, PDFSplitterDownloadView, PDFSplitterZipDownloadView
)

urlpatterns = [
    path('merge/', PDFMergerView.as_view(), name='pdf_merger'),
    path('merge/download/', PDFMergerDownloadView.as_view(), name='pdf_merger_download'),
    path('split/', PDFSplitterView.as_view(), name='pdf_splitter'),
    path('split/download/<int:idx>/', PDFSplitterDownloadView.as_view(), name='pdf_splitter_download'),
    path('split/download_zip/', PDFSplitterZipDownloadView.as_view(), name='pdf_splitter_zip_download'),
]