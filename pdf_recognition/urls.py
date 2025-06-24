from django.urls import path
from .views import OCRTextRecognizerView, OCRTextDownloadView

urlpatterns = [
    path('ocr/', OCRTextRecognizerView.as_view(), name='ocr_text_recognizer'),
    path('ocr/download/', OCRTextDownloadView.as_view(), name='download_ocr_txt'),
]