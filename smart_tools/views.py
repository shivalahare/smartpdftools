from django.shortcuts import render
from django.views import View
from django.utils.decorators import method_decorator
from django.views.decorators.csrf import ensure_csrf_cookie

@method_decorator(ensure_csrf_cookie, name='dispatch')
class SmartDocumentScannerView(View):
    template_name = 'smart_tools/document_scanner.html'

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        context = {
            "error": "🚀 Upgrade required: This feature is available for premium users only. Please upgrade your account to access AI-powered document scanning."
        }
        return render(request, self.template_name, context)

@method_decorator(ensure_csrf_cookie, name='dispatch')
class SmartFormFillerView(View):
    template_name = 'smart_tools/form_filler.html'

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        context = {
            "error": "🚀 Upgrade required: This feature is available for premium users only. Please upgrade your account to access AI-powered form filling."
        }
        return render(request, self.template_name, context)

@method_decorator(ensure_csrf_cookie, name='dispatch')
class DocumentDataAnalyzerView(View):
    template_name = 'smart_tools/data_analyzer.html'

    def get(self, request):
        return render(request, self.template_name)

    def post(self, request):
        context = {
            "error": "🚀 Upgrade required: This feature is available for premium users only. Please upgrade your account to access AI-powered data analysis."
        }
        return render(request, self.template_name, context)
