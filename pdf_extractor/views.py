from django.shortcuts import render, redirect
from django.http import FileResponse
from django.views import View
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import ensure_csrf_cookie
import pdfplumber, pandas as pd, uuid, os, time
from django.conf import settings
from pathlib import Path
import io

# Define the temp directory
TEMP_DIR = settings.BASE_DIR / 'temp_csv'

# Create the temp directory if it doesn't exist
os.makedirs(TEMP_DIR, exist_ok=True)

@method_decorator(ensure_csrf_cookie, name='dispatch')
class TableExtractorView(View):
    template_name = 'pdf_extractor/table_extractor.html'

    def get(self, request):
        return render(request, self.template_name, {})

    def post(self, request):
        context = {}
        pdf_file = request.FILES.get('pdf_file')
        if not pdf_file or not pdf_file.name.endswith('.pdf'):
            context['error'] = "Please upload a valid PDF file."
            return render(request, self.template_name, context)

        all_tables = []
        try:
            with pdfplumber.open(pdf_file) as pdf:
                for page_num, page in enumerate(pdf.pages, 1):
                    tables = page.extract_tables()
                    for table_num, table in enumerate(tables, 1):
                        if table and len(table) > 0:
                            df = pd.DataFrame(table[1:], columns=table[0]) if len(table) > 1 else pd.DataFrame(table)
                            df.attrs['page'] = page_num
                            df.attrs['table'] = table_num
                            all_tables.append(df)
        except Exception as e:
            context['error'] = str(e)
            return render(request, self.template_name, context)

        if all_tables:
            # Calculate total rows and cells
            total_rows = sum(len(df) for df in all_tables)
            total_cells = sum(df.size for df in all_tables)
            
            # Ensure the directory exists before saving
            os.makedirs(TEMP_DIR, exist_ok=True)
            
            session_id = str(uuid.uuid4())
            csv_path = TEMP_DIR / f"{session_id}.csv"
            pd.concat(all_tables, ignore_index=True).to_csv(csv_path, index=False)
            request.session['csv_path'] = str(csv_path)

            html_tables = [df.to_html(classes='data', index=False) for df in all_tables]
            context.update({
                'tables': html_tables,
                'has_tables': True,
                'total_rows': total_rows,
                'total_cells': total_cells
            })
        else:
            context['no_tables'] = True

        return render(request, self.template_name, context)

class TableDownloadView(View):
    def get(self, request):
        csv_path = request.session.get('csv_path')
        if csv_path and os.path.exists(csv_path):
            return FileResponse(open(csv_path, 'rb'), as_attachment=True, filename='extracted_tables.csv')
        return redirect('table_extractor')

@method_decorator(ensure_csrf_cookie, name='dispatch')
class TextExtractorView(View):
    template_name = 'pdf_extractor/text_extractor.html'

    def get(self, request):
        return render(request, self.template_name, {})

    def post(self, request):
        context = {}
        pdf_file = request.FILES.get('pdf_file')
        if not pdf_file or not pdf_file.name.endswith('.pdf'):
            context['error'] = "Please upload a valid PDF file."
            return render(request, self.template_name, context)

        all_text = []
        try:
            with pdfplumber.open(pdf_file) as pdf:
                for page_num, page in enumerate(pdf.pages, 1):
                    text = page.extract_text() or ""
                    all_text.append({'page': page_num, 'text': text.strip()})
        except Exception as e:
            context['error'] = str(e)
            return render(request, self.template_name, context)

        if any(t['text'] for t in all_text):
            full_text = "\n\n".join(
                f"--- Page {t['page']} ---\n{t['text']}" for t in all_text if t['text']
            )
            request.session['extracted_text'] = full_text
            context.update({
                'all_text': all_text,
                'has_text': True,
                'total_pages': len(all_text),
                'total_chars': sum(len(t['text']) for t in all_text)
            })
        else:
            context['no_text'] = True

        return render(request, self.template_name, context)

class TextDownloadView(View):
    def get(self, request):
        text_data = request.session.get('extracted_text')
        if text_data:
            filename = f"extracted_text_{uuid.uuid4().hex[:8]}.txt"
            file_obj = io.BytesIO(text_data.encode('utf-8'))
            response = FileResponse(
                file_obj,
                as_attachment=True,
                filename=filename,
                content_type='text/plain'
            )
            return response
        return redirect('text_extractor')

class CleanupTempFilesView(View):
    def get(self, request):
        for file in os.listdir(TEMP_DIR):
            file_path = TEMP_DIR / file
            if file_path.is_file() and time.time() - os.path.getmtime(file_path) > 3600:
                os.remove(file_path)
        return redirect('table_extractor')
