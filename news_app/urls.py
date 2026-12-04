"""
URL configuration for the NewsHub project.

Routes requests to the Django admin site, NewsHub web
application, and REST API endpoints.
"""
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('news.urls')),

    # REST API endpoints
    path('api/', include('news.api_urls')),
]
