from django.shortcuts import render, redirect
from django.views import View
from django.http import FileResponse
from io import BytesIO
from django.urls import reverse
import os
import uuid
import tempfile
from PyPDF2 import PdfReader, PdfWriter
import subprocess

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMP_OUTPUT_DIR = os.path.join(BASE_DIR, "temp_dir")
os.makedirs(TEMP_OUTPUT_DIR, exist_ok=True)

class PDFCompressorView(View):
    template_name = 'pdf_compressor/pdf_compressor.html'

    def get(self, request):
        request.session.pop('pdf_compressor', None)
        return render(request, self.template_name)

    def post(self, request):
        context = {}
        pdf_file = request.FILES.get('pdf_file')
        compression_level = int(request.POST.get('compression_level', 60))  # Get from slider
        if not pdf_file or not pdf_file.name.endswith('.pdf'):
            context['error'] = "Please upload a valid PDF file."
            return render(request, self.template_name, context)

        unique_id = str(uuid.uuid4())
        temp_pdf_path = os.path.join(TEMP_OUTPUT_DIR, f"compress_{unique_id}_input.pdf")
        compressed_pdf_path = os.path.join(TEMP_OUTPUT_DIR, f"compressed_{unique_id}.pdf")
        try:
            # Save uploaded PDF
            with open(temp_pdf_path, 'wb') as f:
                for chunk in pdf_file.chunks():
                    f.write(chunk)

            # Map slider value to Ghostscript quality
            if compression_level >= 80:
                gs_quality = '/screen'    # Smallest size, lowest quality
            elif compression_level >= 50:
                gs_quality = '/ebook'     # Good compression, decent quality
            elif compression_level >= 30:
                gs_quality = '/printer'   # Less compression, higher quality
            else:
                gs_quality = '/prepress'  # Least compression, best quality

            # Run Ghostscript to compress PDF
            gs_command = [
                'gs',
                '-sDEVICE=pdfwrite',
                '-dCompatibilityLevel=1.4',
                f'-dPDFSETTINGS={gs_quality}',
                '-dNOPAUSE',
                '-dQUIET',
                '-dBATCH',
                f'-sOutputFile={compressed_pdf_path}',
                temp_pdf_path
            ]
            subprocess.run(gs_command, check=True)

            original_size = os.path.getsize(temp_pdf_path)
            compressed_size = os.path.getsize(compressed_pdf_path)
            reduction = 100 * (original_size - compressed_size) / original_size if original_size else 0

            request.session['pdf_compressor'] = compressed_pdf_path
            context['success'] = "Compression successful! Click below to download your compressed PDF."
            context['download_url'] = reverse('pdf_compressor_download')
            context['original_size'] = original_size
            context['compressed_size'] = compressed_size
            context['reduction'] = f"{reduction:.1f}"
            context['compression_level'] = compression_level
        except Exception as e:
            context['error'] = f"Compression failed: {e}"
            if os.path.exists(temp_pdf_path):
                os.remove(temp_pdf_path)
            if os.path.exists(compressed_pdf_path):
                os.remove(compressed_pdf_path)
        return render(request, self.template_name, context)

class PDFCompressorDownloadView(View):
    def get(self, request):
        compressed_pdf_path = request.session.get('pdf_compressor')
        if compressed_pdf_path and os.path.exists(compressed_pdf_path):
            # Read file into memory, then delete from disk and session
            with open(compressed_pdf_path, 'rb') as f:
                file_data = f.read()
            try:
                os.remove(compressed_pdf_path)
            except Exception:
                pass
            request.session.pop('pdf_compressor', None)
            return FileResponse(BytesIO(file_data), as_attachment=True, filename='compressed.pdf')
        # Always clear session key if file/session missing, then redirect
        request.session.pop('pdf_compressor', None)
        return redirect('pdf_compressor')
