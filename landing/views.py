from django.shortcuts import render
from django.http import HttpResponse

def ads_txt_view(request):
    content = "google.com, pub-6454086284747102, DIRECT, f08c47fec0942fa0"
    return HttpResponse(content, content_type="text/plain")

def robots_txt(request):
    lines = [
        "User-agent: *",
        "Disallow: /admin/",
        "Disallow: /static/",
        "Disallow: /media/",
        "Allow: /",
        "Sitemap: https://smartpdftools.site/sitemap.xml",
    ]
    content = "\n".join(lines)
    return HttpResponse(content, content_type="text/plain")


def index(request):
    return render(request, 'landing/index.html')

def about(request):
    return render(request, 'landing/about.html')

def contact(request):
    return render(request, 'landing/contact.html')