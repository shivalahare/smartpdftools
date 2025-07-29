from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path , include

from pdf_compressor.views import (
    PDFCompressorView, PDFCompressorDownloadView
)
from pdf_converter.views import (
    ExcelToPDFView, WordToPDFView, PDFToImageView,
    ExcelPDFDownloadView, WordPDFDownloadView, PDFImageDownloadView
)
from pdf_editor.views import (
    PDFMergerView, PDFMergerDownloadView,
    PDFSplitterView, PDFSplitterDownloadView, PDFSplitterZipDownloadView
)
from pdf_extractor.views import (
    TableExtractorView, TableDownloadView,
    TextExtractorView, TextDownloadView,
    CleanupTempFilesView
)
from pdf_recognition.views import (
    OCRTextRecognizerView, OCRTextDownloadView
)
from smart_tools.views import (
    SmartDocumentScannerView,
    SmartFormFillerView,
    DocumentDataAnalyzerView,
)
from django.conf.urls import handler404 , handler500

# Importing the necessary modules for URL routing in a Django project.
urlpatterns = [
    path('supersecure/', admin.site.urls),
    path('', include('landing.urls')),
    path('accounts/', include('accounts.urls')),

    # ✅ Optimized Tool URLs
    path('convert-word-to-pdf-free/', WordToPDFView.as_view(), name='word_to_pdf'),
    path('convert-word-to-pdf-free/download/<uuid:file_id>/', WordPDFDownloadView.as_view(), name='word_pdf_download'),
    path('convert-excel-to-pdf-free/', ExcelToPDFView.as_view(), name='excel_to_pdf'),
    path('convert-excel-to-pdf-free/download/<uuid:file_id>/', ExcelPDFDownloadView.as_view(), name='excel_pdf_download'),
    path('convert-pdf-to-image-free/', PDFToImageView.as_view(), name='pdf_to_image'),
    path('convert-pdf-to-image-free/download/<uuid:file_id>/<int:page>/', PDFImageDownloadView.as_view(), name='pdf_image_download'),
    path('merge-pdf-files-free/', PDFMergerView.as_view(), name='pdf_merger'),
    path('merge-pdf-files-free/download/', PDFMergerDownloadView.as_view(), name='pdf_merger_download'),
    path('split-pdf-pages-free/', PDFSplitterView.as_view(), name='pdf_splitter'),
    path('split-pdf-pages-free/download/<int:idx>/', PDFSplitterDownloadView.as_view(), name='pdf_splitter_download'),
    path('split-pdf-pages-free/download-zip/', PDFSplitterZipDownloadView.as_view(), name='pdf_splitter_zip_download'),
    path('extract-text-from-pdf-free/', TextExtractorView.as_view(), name='text_extractor'),
    path('extract-text-from-pdf-free/download/', TextDownloadView.as_view(), name='download_txt'),
    path('cleanup-temp-files/', CleanupTempFilesView.as_view(), name='cleanup'),
    path('extract-tables-from-pdf-free/', TableExtractorView.as_view(), name='table_extractor'),
    path('extract-tables-from-pdf-free/download/', TableDownloadView.as_view(), name='download_csv'),
    path('compress-pdf-file-free/', PDFCompressorView.as_view(), name='pdf_compressor'),
    path('compress-pdf-file-free/download', PDFCompressorDownloadView.as_view(), name='pdf_compressor_download'),
    path('extract-text-from-scanned-pdf-free/', OCRTextRecognizerView.as_view(), name='ocr_text_recognizer'),
    path('extract-text-from-scanned-pdf-free/download/', OCRTextDownloadView.as_view(), name='download_ocr_txt'),
    path('document-scanner-free/', SmartDocumentScannerView.as_view(), name='document_scanner'),
    path('fill-pdf-forms-free/', SmartFormFillerView.as_view(), name='form_filler'),
    path('analyze-data-in-pdf-free/', DocumentDataAnalyzerView.as_view(), name='data_analyzer'),
]

#  Serve static/media in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Custom error handlers
handler404 = 'landing.views.custom_404'
handler500 = 'landing.views.custom_500'