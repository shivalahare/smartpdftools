from django.shortcuts import render
from django.views import View
from django.http import FileResponse, Http404
import os
import tempfile
import uuid
import pandas as pd
from fpdf import FPDF
from docx2pdf import convert as docx2pdf_convert
from pdf2image import convert_from_path
import subprocess

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMP_OUTPUT_DIR = os.path.join(BASE_DIR, "temp_dir")
os.makedirs(TEMP_OUTPUT_DIR, exist_ok=True)

class ExcelToPDFView(View):
    template_name = 'pdf_converter/excel_to_pdf.html'

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        context = {}
        excel_file = request.FILES.get('excel_file')
        if not excel_file or not (excel_file.name.endswith('.xlsx') or excel_file.name.endswith('.xls')):
            context['error'] = "Please upload a valid Excel file."
            return render(request, self.template_name, context)

        try:
            unique_id = str(uuid.uuid4())
            ext = os.path.splitext(excel_file.name)[1]
            temp_excel_path = os.path.join(TEMP_OUTPUT_DIR, f"{unique_id}{ext}")
            with open(temp_excel_path, 'wb') as f:
                for chunk in excel_file.chunks():
                    f.write(chunk)

            pdf_path = os.path.join(TEMP_OUTPUT_DIR, f"{unique_id}.pdf")

            # Use LibreOffice to convert Excel to PDF
            result = subprocess.run([
                'libreoffice',
                '--headless',
                '--convert-to', 'pdf',
                '--outdir', TEMP_OUTPUT_DIR,
                temp_excel_path
            ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)

            # LibreOffice will output PDF with the same base name as the Excel file
            generated_pdf = os.path.join(
                TEMP_OUTPUT_DIR,
                os.path.splitext(os.path.basename(temp_excel_path))[0] + '.pdf'
            )

            # Rename to our expected pdf_path for consistency
            if os.path.exists(generated_pdf):
                os.rename(generated_pdf, pdf_path)
                os.remove(temp_excel_path)
                context['pdf_url'] = f"/converter/excel-to-pdf/download/{unique_id}/"
                context['success'] = "Conversion successful! Click below to download your PDF."
            else:
                context['error'] = "Conversion failed: LibreOffice did not produce a PDF."
                os.remove(temp_excel_path)
            return render(request, self.template_name, context)
        except Exception as e:
            context['error'] = f"Conversion failed: {e}"
            if os.path.exists(temp_excel_path):
                os.remove(temp_excel_path)
            return render(request, self.template_name, context)

class ExcelPDFDownloadView(View):
    def get(self, request, file_id):
        pdf_path = os.path.join(TEMP_OUTPUT_DIR, f"{file_id}.pdf")
        if not os.path.exists(pdf_path):
            raise Http404("File not found.")
        response = FileResponse(open(pdf_path, 'rb'), as_attachment=True, filename='converted.pdf')
        # Delete after download
        try:
            os.remove(pdf_path)
        except Exception:
            pass
        return response

class WordToPDFView(View):
    template_name = 'pdf_converter/word_to_pdf.html'

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        context = {}
        word_file = request.FILES.get('word_file')
        if not word_file or not (word_file.name.endswith('.docx') or word_file.name.endswith('.doc')):
            context['error'] = "Please upload a valid Word (.docx or .doc) file."
            return render(request, self.template_name, context)

        try:
            unique_id = str(uuid.uuid4())
            ext = os.path.splitext(word_file.name)[1]
            temp_word_path = os.path.join(TEMP_OUTPUT_DIR, f"{unique_id}{ext}")
            with open(temp_word_path, 'wb') as f:
                for chunk in word_file.chunks():
                    f.write(chunk)

            pdf_path = os.path.join(TEMP_OUTPUT_DIR, f"{unique_id}.pdf")

            # Use LibreOffice to convert Word to PDF
            result = subprocess.run([
                'libreoffice',
                '--headless',
                '--convert-to', 'pdf',
                '--outdir', TEMP_OUTPUT_DIR,
                temp_word_path
            ], stdout=subprocess.PIPE, stderr=subprocess.PIPE)

            generated_pdf = os.path.join(
                TEMP_OUTPUT_DIR,
                os.path.splitext(os.path.basename(temp_word_path))[0] + '.pdf'
            )

            if os.path.exists(generated_pdf):
                os.rename(generated_pdf, pdf_path)
                os.remove(temp_word_path)
                context['pdf_url'] = f"/converter/word-to-pdf/download/{unique_id}/"
                context['success'] = "Conversion successful! Click below to download your PDF."
            else:
                context['error'] = "Conversion failed: LibreOffice did not produce a PDF."
                os.remove(temp_word_path)
            return render(request, self.template_name, context)
        except Exception as e:
            context['error'] = f"Conversion failed: {e}"
            if os.path.exists(temp_word_path):
                os.remove(temp_word_path)
            return render(request, self.template_name, context)

class WordPDFDownloadView(View):
    def get(self, request, file_id):
        pdf_path = os.path.join(TEMP_OUTPUT_DIR, f"{file_id}.pdf")
        if not os.path.exists(pdf_path):
            raise Http404("File not found.")
        response = FileResponse(open(pdf_path, 'rb'), as_attachment=True, filename='converted.pdf')
        # Delete after download
        try:
            os.remove(pdf_path)
        except Exception:
            pass
        return response

class PDFToImageView(View):
    template_name = 'pdf_converter/pdf_to_image.html'

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        context = {}
        pdf_file = request.FILES.get('pdf_file')
        image_format = request.POST.get('img_format', 'png').lower()
        if not pdf_file or not pdf_file.name.endswith('.pdf'):
            context['error'] = "Please upload a valid PDF file."
            return render(request, self.template_name, context)
        if image_format not in ['png', 'jpg', 'webp']:
            context['error'] = "Invalid image format selected."
            return render(request, self.template_name, context)

        try:
            with tempfile.NamedTemporaryFile(delete=False, suffix='.pdf') as tmp:
                for chunk in pdf_file.chunks():
                    tmp.write(chunk)
                tmp_path = tmp.name

            images = convert_from_path(tmp_path)
            unique_id = str(uuid.uuid4())
            image_urls = []
            for i, img in enumerate(images):
                img_path = os.path.join(TEMP_OUTPUT_DIR, f"{unique_id}_page_{i+1}.{image_format}")
                img.save(img_path, image_format.upper())
                image_urls.append(f"/converter/pdf-to-image/download/{unique_id}/{i+1}/")
            os.remove(tmp_path)

            context['image_urls'] = image_urls
            context['success'] = "Conversion successful! Download your images below."
            return render(request, self.template_name, context)
        except Exception as e:
            context['error'] = f"Conversion failed: {e}"
            if os.path.exists(tmp_path):
                os.remove(tmp_path)
            return render(request, self.template_name, context)

class PDFImageDownloadView(View):
    def get(self, request, file_id, page):
        img_path = None
        for ext in ['png', 'jpg', 'webp']:
            candidate = os.path.join(TEMP_OUTPUT_DIR, f"{file_id}_page_{page}.{ext}")
            if os.path.exists(candidate):
                img_path = candidate
                break
        if not img_path:
            raise Http404("Image not found.")
        filename = os.path.basename(img_path)
        response = FileResponse(open(img_path, 'rb'), as_attachment=True, filename=filename)
        # Delete after download
        try:
            os.remove(img_path)
        except Exception:
            pass
        return response
