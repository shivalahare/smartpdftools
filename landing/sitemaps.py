from django.contrib.sitemaps import Sitemap
from django.urls import reverse, NoReverseMatch
from datetime import datetime

class StaticViewSitemap(Sitemap):
    changefreq = "monthly"

    def items(self):
        return [
            "index", "about", "contact",
            "privacy_policy", "terms_of_service", "cookie_policy",
            "login", "register",
            "excel_to_pdf", "word_to_pdf", "pdf_to_image",
            "table_extractor", "text_extractor",
            "pdf_merger", "pdf_splitter", "pdf_compressor",
            "ocr_text_recognizer", "document_scanner", "form_filler", "data_analyzer",
        ]

    def location(self, item):
        try:
            return reverse(item)
        except NoReverseMatch:
            return f"/{item}/"  # fallback if not named correctly (avoid if possible)

    def priority(self, item):
        # High-priority tools
        high_priority_items = [
            "index", "table_extractor", "ocr_text_recognizer", "pdf_merger", "pdf_splitter",
        ]
        return 0.9 if item in high_priority_items else 0.8

    def changefreq(self, item):
        # Homepage and key tools updated more often
        weekly_items = ["index", "form_filler", "data_analyzer"]
        return "weekly" if item in weekly_items else "monthly"

    def lastmod(self, item):
        # For now use current date; in future link to model update time
        return datetime.now()
