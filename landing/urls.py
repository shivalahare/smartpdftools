from django.contrib.sitemaps.views import sitemap
from landing.sitemaps import StaticViewSitemap
from django.views.generic import TemplateView
from django.urls import path
from . import views

sitemaps = {
    'static': StaticViewSitemap,
}

urlpatterns = [
    path('', views.index, name='index'),
    path('about/', views.about, name='about'),
    path('contact/', views.contact, name='contact'),
    path("privacy-policy", TemplateView.as_view(template_name="landing/index.html"), name="privacy_policy"),
    path("terms-of-service", TemplateView.as_view(template_name="landing/index.html"), name="terms_of_service"),
    path("cookie-policy", TemplateView.as_view(template_name="landing/index.html"), name="cookie_policy"),
    path('ads.txt', views.ads_txt_view, name='ads_txt'),
    path("robots.txt", views.robots_txt, name="robots_txt"),
    path("sitemap.xml", sitemap, {'sitemaps': sitemaps}, name='django.contrib.sitemaps.views.sitemap'),
    path('subscribe/', views.subscribe_newsletter, name='subscribe_newsletter'),
]
