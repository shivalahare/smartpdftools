from django.urls import path
from .views import (
    TableExtractorView, TableDownloadView,
    TextExtractorView, TextDownloadView,
    CleanupTempFilesView
)

urlpatterns = [
    path('table-extractor/', TableExtractorView.as_view(), name='table_extractor'),
    path('table-extractor/download/', TableDownloadView.as_view(), name='download_csv'),
    path('text-extractor/', TextExtractorView.as_view(), name='text_extractor'),
    path('text-extractor/download/', TextDownloadView.as_view(), name='download_txt'),
    path('cleanup/', CleanupTempFilesView.as_view(), name='cleanup'),
]
