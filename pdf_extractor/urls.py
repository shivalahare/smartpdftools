from django.urls import path
from . import views

urlpatterns = [
    path('table-extractor/', views.table_extractor, name='table_extractor'),
    path('download/', views.download_csv, name='download'),
    path('cleanup/', views.cleanup_temp_files, name='cleanup'),
]
