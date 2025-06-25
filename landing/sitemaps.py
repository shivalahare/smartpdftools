from django.contrib.sitemaps import Sitemap
from django.urls import reverse, NoReverseMatch

class StaticViewSitemap(Sitemap):
    changefreq = "monthly"
    priority = 0.5

    def items(self):
        return [
            "index",           # Your landing page
            "about",          # Static views
            "contact",        # Static views
            "privacy_policy", # Static views
            "terms_of_service", # Static views
            "cookie_policy",  # Static views
            "subscribe_newsletter", # Static views
            "login",         # Static views
            "register",      # Static views
            "excel_to_pdf",   # Tool routes
            "word_to_pdf",    # Tool routes
            "pdf_to_image",   # Tool routes
            "table_extractor", # Tool routes
            "text_extractor",  # Tool routes
            "pdf_merger",      # Tool routes
            "pdf_splitter",    # Tool routes
            "pdf_compressor",   # Tool routes
            "document_scanner", # Tool routes
            "form_filler",      # Tool routes
            "data_analyzer",    # Tool routes
            "ads_txt",        # Static views
            "robots_txt",     # Static views
            "sitemap.xml",     # Static views
        ]

    def location(self, item):
            try:
                return reverse(item)
            except NoReverseMatch:
                return f"/{item}/"  # fallback if route exists without name (or skip it)
