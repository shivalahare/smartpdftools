from django.contrib.sitemaps import Sitemap
from django.urls import reverse, NoReverseMatch

class StaticViewSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.5

    def items(self):
        return [
            "home",           # Your landing page
            "about",          # Static views
            "contact",        # Static views
            "table_extractor", # Tool routes
            "text_extractor",  # Tool routes
            "excel_to_pdf",   # Tool routes
            "word_to_pdf",    # Tool routes
            "pdf_to_image",   # Tool routes
            "pdf_to_word",    # Tool routes
            "pdf_to_text",    # Tool routes
            "pdf_merger",      # Tool routes
            "pdf_splitter",    # Tool routes
        ]

    def location(self, item):
            try:
                return reverse(item)
            except NoReverseMatch:
                return f"/{item}/"  # fallback if route exists without name (or skip it)
