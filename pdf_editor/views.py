from django.shortcuts import render, redirect
from django.views import View
from django.http import FileResponse, Http404, HttpResponse
import os
import uuid
import zipfile
from pypdf import PdfReader, PdfWriter

BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
TEMP_OUTPUT_DIR = os.path.join(BASE_DIR, "temp_dir")
os.makedirs(TEMP_OUTPUT_DIR, exist_ok=True)

class PDFMergerView(View):
    template_name = 'pdf_editor/pdf_merger.html'

    def get(self, request):
        request.session.pop('merged_pdf', None)
        return render(request, self.template_name)

    def post(self, request):
        context = {}
        files = request.FILES.getlist('pdf_files')
        if not files or len(files) < 2:
            context['error'] = "Please upload at least two PDF files to merge."
            return render(request, self.template_name, context)

        unique_id = str(uuid.uuid4())
        merged_pdf_path = os.path.join(TEMP_OUTPUT_DIR, f"merged_{unique_id}.pdf")
        writer = PdfWriter()
        try:
            for f in files:
                with open(os.path.join(TEMP_OUTPUT_DIR, f"{unique_id}_{f.name}"), 'wb') as temp_f:
                    for chunk in f.chunks():
                        temp_f.write(chunk)
                reader = PdfReader(os.path.join(TEMP_OUTPUT_DIR, f"{unique_id}_{f.name}"))
                for page in reader.pages:
                    writer.add_page(page)
                os.remove(os.path.join(TEMP_OUTPUT_DIR, f"{unique_id}_{f.name}"))
            with open(merged_pdf_path, 'wb') as out_f:
                writer.write(out_f)
            request.session['merged_pdf'] = merged_pdf_path
            context['success'] = "PDFs merged successfully! Click below to download."
            context['download_url'] = "/editor/merge/download/"
        except Exception as e:
            context['error'] = f"Merge failed: {e}"
        return render(request, self.template_name, context)

class PDFMergerDownloadView(View):
    def get(self, request):
        merged_pdf_path = request.session.get('merged_pdf')
        if merged_pdf_path and os.path.exists(merged_pdf_path):
            response = FileResponse(open(merged_pdf_path, 'rb'), as_attachment=True, filename='merged.pdf')
            try:
                os.remove(merged_pdf_path)
            except Exception:
                pass
            del request.session['merged_pdf']
            return response
        raise Http404("File not found.")

class PDFSplitterView(View):
    template_name = 'pdf_editor/pdf_splitter.html'

    def get(self, request):
        request.session.pop('split_files', None)
        request.session.pop('split_zip', None)
        return render(request, self.template_name)

    def post(self, request):
        context = {}
        pdf_file = request.FILES.get('pdf_file')
        page_ranges = request.POST.get('page_ranges', '').strip()
        if not pdf_file or not pdf_file.name.endswith('.pdf'):
            context['error'] = "Please upload a valid PDF file."
            return render(request, self.template_name, context)

        unique_id = str(uuid.uuid4())
        temp_pdf_path = os.path.join(TEMP_OUTPUT_DIR, f"split_{unique_id}_input.pdf")
        with open(temp_pdf_path, 'wb') as f:
            for chunk in pdf_file.chunks():
                f.write(chunk)

        split_files = []
        try:
            reader = PdfReader(temp_pdf_path)
            num_pages = len(reader.pages)
            # If no page_ranges or "all", split every page
            if not page_ranges or page_ranges.lower() == "all":
                ranges = [(i+1, i+1) for i in range(num_pages)]
            else:
                ranges = []
                for part in page_ranges.split(','):
                    if '-' in part:
                        start, end = part.split('-')
                        ranges.append((int(start), int(end)))
                    else:
                        page = int(part)
                        ranges.append((page, page))
            for idx, (start, end) in enumerate(ranges, 1):
                writer = PdfWriter()
                for i in range(start-1, end):
                    if 0 <= i < num_pages:
                        writer.add_page(reader.pages[i])
                split_path = os.path.join(TEMP_OUTPUT_DIR, f"split_{unique_id}_{idx}.pdf")
                with open(split_path, 'wb') as out_f:
                    writer.write(out_f)
                split_files.append(split_path)
            os.remove(temp_pdf_path)

            # Create ZIP file
            zip_path = os.path.join(TEMP_OUTPUT_DIR, f"split_{unique_id}_all.zip")
            with zipfile.ZipFile(zip_path, 'w') as zipf:
                for idx, split_path in enumerate(split_files, 1):
                    arcname = f"split_part_{idx}.pdf"
                    zipf.write(split_path, arcname)
            request.session['split_files'] = split_files
            request.session['split_zip'] = zip_path

            context['success'] = "PDF split successfully! Download your files below."
            context['split_downloads'] = [
                (f"/editor/split/download/{idx}/", f"split_part_{idx}.pdf")
                for idx in range(1, len(split_files)+1)
            ]
            context['zip_download_url'] = "/editor/split/download_zip/"
        except Exception as e:
            context['error'] = f"Split failed: {e}"
            if os.path.exists(temp_pdf_path):
                os.remove(temp_pdf_path)
        return render(request, self.template_name, context)

class PDFSplitterDownloadView(View):
    def get(self, request, idx):
        split_files = request.session.get('split_files', [])
        try:
            idx = int(idx) - 1
            split_path = split_files[idx]
            if os.path.exists(split_path):
                response = FileResponse(open(split_path, 'rb'), as_attachment=True, filename=f"split_part_{idx+1}.pdf")
                try:
                    os.remove(split_path)
                except Exception:
                    pass
                # Remove from session
                split_files[idx] = None
                request.session['split_files'] = [f for f in split_files if f]
                return response
        except Exception:
            pass
        raise Http404("File not found.")

class PDFSplitterZipDownloadView(View):
    def get(self, request):
        zip_path = request.session.get('split_zip')
        if zip_path and os.path.exists(zip_path):
            response = FileResponse(open(zip_path, 'rb'), as_attachment=True, filename="split_pdfs.zip")
            try:
                os.remove(zip_path)
            except Exception:
                pass
            request.session.pop('split_zip', None)
            return response
        raise Http404("ZIP file not found.")
