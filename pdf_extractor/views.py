from django.shortcuts import render, redirect
from django.http import FileResponse
from django.views import View
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import ensure_csrf_cookie
import pdfplumber, pandas as pd, uuid, os, time
from django.conf import settings
from pathlib import Path
import io
import json

# Define the temp directory
TEMP_DIR = settings.BASE_DIR / 'temp_dir'

# Create the temp directory if it doesn't exist
os.makedirs(TEMP_DIR, exist_ok=True)

@method_decorator(ensure_csrf_cookie, name='dispatch')
class TableExtractorView(View):
    template_name = 'pdf_extractor/table_extractor.html'

    def get(self, request):
        request.session.pop('tables_file', None)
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
            total_rows = sum(len(df) for df in all_tables)
            total_cells = sum(df.size for df in all_tables)
            html_tables = [df.to_html(classes='data', index=False) for df in all_tables]
            # Save to temp file
            unique_id = uuid.uuid4().hex
            temp_csv_path = TEMP_DIR / f"tables_{unique_id}.csv"
            pd.concat(all_tables, ignore_index=True).to_csv(temp_csv_path, index=False)
            request.session['tables_file'] = str(temp_csv_path)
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
        temp_csv_path = request.session.get('tables_file')
        if temp_csv_path and os.path.exists(temp_csv_path):
            response = FileResponse(
                open(temp_csv_path, 'rb'),
                as_attachment=True,
                filename='extracted_tables.csv',
                content_type='text/csv'
            )
            # Delete file and session key after download
            try:
                os.remove(temp_csv_path)
            except Exception:
                pass
            del request.session['tables_file']
            return response
        return redirect('table_extractor')

@method_decorator(ensure_csrf_cookie, name='dispatch')
class TextExtractorView(View):
    template_name = 'pdf_extractor/text_extractor.html'

    def get(self, request):
        request.session.pop('text_file', None)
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
            unique_id = uuid.uuid4().hex
            temp_txt_path = TEMP_DIR / f"text_{unique_id}.txt"
            with open(temp_txt_path, 'w', encoding='utf-8') as f:
                f.write(full_text)
            request.session['text_file'] = str(temp_txt_path)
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
        temp_txt_path = request.session.get('text_file')
        if temp_txt_path and os.path.exists(temp_txt_path):
            filename = f"extracted_text_{uuid.uuid4().hex[:8]}.txt"
            response = FileResponse(
                open(temp_txt_path, 'rb'),
                as_attachment=True,
                filename=filename,
                content_type='text/plain'
            )
            # Delete file and session key after download
            try:
                os.remove(temp_txt_path)
            except Exception:
                pass
            del request.session['text_file']
            return response
        return redirect('text_extractor')

class CleanupTempFilesView(View):
    def get(self, request):
        for file in os.listdir(TEMP_DIR):
            file_path = TEMP_DIR / file
            if file_path.is_file() and time.time() - os.path.getmtime(file_path) > 3600:
                os.remove(file_path)
        return redirect('table_extractor')
