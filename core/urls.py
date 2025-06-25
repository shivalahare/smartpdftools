from django.contrib import admin
from django.conf import settings
from django.conf.urls.static import static
from django.urls import path , include
from django.conf.urls import handler404 , handler500

# Importing the necessary modules for URL routing in a Django project.
urlpatterns = [
    path('supersecure/', admin.site.urls),
    path('', include('landing.urls')),
    path('accounts/', include('accounts.urls')),
    path('extractor/', include('pdf_extractor.urls')),
    path('converter/', include('pdf_converter.urls')),
    path('editor/', include('pdf_editor.urls')),
    path('compressor/', include('pdf_compressor.urls')),
    path('recognition/', include('pdf_recognition.urls')),
    path('smart_tools/', include('smart_tools.urls')),
]

#  Serve static/media in development
if settings.DEBUG:
    urlpatterns += static(settings.MEDIA_URL, document_root=settings.MEDIA_ROOT)
    urlpatterns += static(settings.STATIC_URL, document_root=settings.STATIC_ROOT)

# Custom error handlers
handler404 = 'landing.views.custom_404'
handler500 = 'landing.views.custom_500'