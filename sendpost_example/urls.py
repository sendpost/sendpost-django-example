"""URL configuration for sendpost_example project."""
from django.urls import path, include

urlpatterns = [
    path('api/', include('emails.urls')),
]
