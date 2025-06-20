from django.urls import path
from . import views

urlpatterns = [
    path('table-extractor/', views.table_extractor, name='table_extractor'),
    path('text-extractor/', views.text_extractor, name='text_extractor'),  # <-- Add this line
    path('download/', views.download_csv, name='download'),
    path('cleanup/', views.cleanup_temp_files, name='cleanup'),
    path('text-extractor/download/', views.download_txt, name='download_txt'),
]
