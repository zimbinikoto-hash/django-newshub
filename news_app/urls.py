from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    path('admin/', admin.site.urls),
    path('', include('news.urls')),

    # REST API endpoints
    path('api/', include('news.api_urls')),
]
