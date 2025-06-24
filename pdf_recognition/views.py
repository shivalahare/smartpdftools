from django.shortcuts import render , redirect
from django.views import View
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import ensure_csrf_cookie
from django.http import FileResponse
import os, uuid
from django.conf import settings
from pathlib import Path
from PIL import Image
import pytesseract
import tempfile

TEMP_DIR = Path(settings.BASE_DIR) / 'temp_dir'
os.makedirs(TEMP_DIR, exist_ok=True)

@method_decorator(ensure_csrf_cookie, name='dispatch')
class OCRTextRecognizerView(View):
    template_name = 'pdf_recognition/ocr_text_recognizer.html'

    def get(self, request):
        request.session.pop('ocr_text_file', None)
        return render(request, self.template_name, {})

    def post(self, request):
        context = {}
        upload = request.FILES.get('image_file')
        if not upload or not (upload.name.endswith('.pdf') or upload.name.lower().endswith(('.png', '.jpg', '.jpeg', '.tiff'))):
            context['error'] = "Please upload a valid image or PDF file."
            return render(request, self.template_name, context)

        all_text = []
        try:
            if upload.name.endswith('.pdf'):
                import pdf2image
                images = pdf2image.convert_from_bytes(upload.read())
                for i, img in enumerate(images, 1):
                    text = pytesseract.image_to_string(img)
                    all_text.append({'page': i, 'text': text.strip()})
            else:
                img = Image.open(upload)
                text = pytesseract.image_to_string(img)
                all_text.append({'page': 1, 'text': text.strip()})
        except Exception as e:
            context['error'] = str(e)
            return render(request, self.template_name, context)

        if any(t['text'] for t in all_text):
            full_text = "\n\n".join(
                f"--- Page {t['page']} ---\n{t['text']}" for t in all_text if t['text']
            )
            unique_id = uuid.uuid4().hex
            temp_txt_path = TEMP_DIR / f"ocr_text_{unique_id}.txt"
            with open(temp_txt_path, 'w', encoding='utf-8') as f:
                f.write(full_text)
            request.session['ocr_text_file'] = str(temp_txt_path)
            context.update({
                'all_text': all_text,
                'has_text': True,
                'total_pages': len(all_text),
                'total_chars': sum(len(t['text']) for t in all_text)
            })
        else:
            context['no_text'] = True

        return render(request, self.template_name, context)

class OCRTextDownloadView(View):
    def get(self, request):
        temp_txt_path = request.session.get('ocr_text_file')
        if temp_txt_path and os.path.exists(temp_txt_path):
            filename = f"ocr_text_{uuid.uuid4().hex[:8]}.txt"
            response = FileResponse(
                open(temp_txt_path, 'rb'),
                as_attachment=True,
                filename=filename,
                content_type='text/plain'
            )
            try:
                os.remove(temp_txt_path)
            except Exception:
                pass
            del request.session['ocr_text_file']
            return response
        return redirect('ocr_text_recognizer')
