from django.shortcuts import render, redirect
from django.http import HttpResponse, JsonResponse
from django.contrib import messages
from .models import NewsletterSubscriber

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

def privacy_policy(request):
    return render(request, "legal/privacy_policy.html")

def terms_of_service(request):
    return render(request, "legal/terms_of_service.html")

def cookie_policy(request):
    return render(request, "legal/cookie_policy.html")

def subscribe_newsletter(request):
    if request.method == 'POST':
        email = request.POST.get('email')
        if email:
            if not NewsletterSubscriber.objects.filter(email=email).exists():
                NewsletterSubscriber.objects.create(email=email)
                msg = "Thank you for subscribing!"
                tag = "success"
            else:
                msg = "You are already subscribed."
                tag = "warning"
        else:
            msg = "Please enter a valid email."
            tag = "error"
        if request.headers.get('x-requested-with') == 'XMLHttpRequest':
            return JsonResponse({'message': msg, 'tag': tag})
        # fallback for non-AJAX
        messages.add_message(request, messages.INFO, msg, extra_tags='newsletter')
        return render(request, 'landing/index.html')
    return render(request, 'landing/index.html')